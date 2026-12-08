import doctest
import importlib
import importlib.util
import json
import pkgutil
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from postal_code_validation_claim_audit.audit import claims, evidence, evidence_modules, hand_rolled_modules, prose
from postal_code_validation_claim_audit.phrases import POSTALCODEVALIDATION, NOPOSTALCODEVALIDATION, GENERIC_NAMES, README_PROSE_BAN

ROOT = Path(__file__).resolve().parents[1]
MODULES = ('stdnum.at.postleitzahl', 'stdnum.es.postal_code', 'stdnum.nl.postcode', 'stdnum.se.postnummer')
SEVEN = ('1010', '28001', '11451', '1234 AB', '2611 ET', '0000', '00000')

EXPECTED_POSTALCODEVALIDATION = ('validate postal code', 'validates postal code', 'validating postal code', 'postal code validation', 'postal code validator', 'postal code validation check', 'check postal code', 'checks postal code', 'checking postal code', 'postal code check', 'postal code checker', 'verify postal code', 'verifies postal code', 'verifying postal code', 'postal code verification', 'postal code is valid', 'postal code is invalid', 'valid postal code', 'invalid postal code', 'postal code validity', 'postal code format validation', 'validate postal code format', 'is valid postal code', 'is postal code valid', 'postal code format check', 'check postal code format', 'validate postal code value', 'postal code value validation', 'validate postcode', 'validates postcode', 'validating postcode', 'postcode validation', 'postcode validator', 'check postcode', 'postcode check', 'verify postcode', 'postcode verification', 'valid postcode', 'validate zip code', 'zip code validation', 'zip code validator', 'check zip code', 'zip code check', 'valid zip code', 'austrian postal code validation', 'spanish postal code validation', 'dutch postcode validation', 'swedish postal code validation', 'validate austrian postal code', 'validate dutch postcode')
EXPECTED_NOPOSTALCODEVALIDATION = ('no postal code validation', 'does not validate postal code', 'no postal code validator', 'no postal code validation check', 'does not support postal code validation', 'without postal code validation', 'postal code validation not supported', 'postal code validation not available', 'cannot validate postal code', 'cannot check postal code', 'does not check postal code', 'no postal code check', 'does not verify postal code', 'no postal code verification', 'postal code validation not implemented', 'does not validate postal code format', 'does not check postal code format', 'no postal code format validation', 'does not validate postal code value', 'no postcode validation', 'does not validate postcode', 'no zip code validation', 'does not validate zip code', 'does not validate dutch postcode')
EXPECTED_GENERIC_NAMES = ('validate_postal_code', 'validates_postal_code', 'validating_postal_code', 'postal_code_validation', 'postal_code_validator', 'postal_code_validation_check', 'check_postal_code', 'postal_code_check', 'postal_code_checker', 'verify_postal_code', 'postal_code_verification', 'is_valid_postal_code', 'postal_code_is_valid', 'postal_code_validity', 'validate_postal_code_format', 'postal_code_format_validation', 'validate_postcode', 'postcode_validation', 'postcode_validator', 'check_postcode', 'postcode_check', 'validate_zip_code', 'zip_code_validation', 'austrian_postal_code_validation')
REQUIRED_SENTENCES = ['No postal code in this family has a check digit, so the tool judges shape and, for Austria only, database membership, never a checksum.', 'The Spanish, Dutch, and Swedish modules are format-only, so a pass under any of them never proves the code is a real assigned postcode.', 'The Austrian module is the exception, so a pass under it means the code exists in the numdb database.', 'There is no US ZIP route in this family, so the tool never judges a ZIP5 or ZIP+4 code.', 'There is no UK postcode route in this family, so the tool never judges an outward-plus-inward postcode.', 'There is no German PLZ route in this family, so the Austrian postleitzahl module must never be mistaken for a German one.', 'There is no French, Canadian, Japanese, or Australian postal-code route in this family, so the tool never judges any of those shapes.', 'A generic claim with no country named is the weakest wording in this family, so a doc that claims the generic wording without naming a country matches a call to any one of the four modules.', 'The string 11451 passes both the Spanish and the Swedish modules, so a pass under one of them never proves a pass under the other.', 'The string 28001 passes both the Spanish and the Swedish modules, so a pass under one of them never proves a pass under the other.', 'The string 1010 passes the Austrian module only, so it is not a Spanish, Dutch, or Swedish postcode.', 'The strings 1234 AB and 2611 ET pass the Dutch module only, so they are not Austrian, Spanish, or Swedish postcodes.', 'The Dutch module accepts a country prefix, so NL-2611ET and nl2611et are valid Dutch postcodes.', 'The Swedish module accepts a country prefix, so SE-11418 and se11418 are valid Swedish postcodes.', 'Validate returns a normalised form, so the Dutch module returns 1234 AB for 1234AB and the Swedish module returns 11451 for 114 51, never the input as given.', 'The Spanish module strips inner spaces, so 28 001 is a valid Spanish postal code, while the Austrian module keeps them, so 10 10 is not a valid Austrian postcode.', 'Lowercase letters pass the Dutch module, so 1234 ab is a valid Dutch postcode because compact uppercases it.', 'Fullwidth digits pass all four modules, so the fullwidth string for 1010 is a valid Austrian postcode.', 'Arabic-Indic digits fail all four modules, so the Arabic-Indic string for 1010 is not a valid Austrian postcode.', 'A single-element list validates in all four modules, so validate of a one-item list holding 1010 returns 1010 under Austria.', 'An int input raises InvalidFormat in all four modules, so validate of the integer 1010 is never valid.', 'The empty string raises InvalidLength under Spain but InvalidFormat under Austria, the Netherlands, and Sweden, so do not assert one empty-string rule for all four modules.', 'The Austrian module checks a database, so 1000 fails even though it is four digits, and there is no range leg to appeal to.', 'The Spanish province leg is a string comparison, so 01000 and 52000 pass while 00999 and 53000 fail on the component leg.', 'The Dutch letter blacklist is case-insensitive after uppercasing, so 1234 sa fails exactly like 1234 SA.', 'The Dutch first digit must be 1 to 9, so 0000 AA fails on format while 1000 AA and 9999 ZZ pass.', 'The Swedish leading-zero rule fires on format before length, so 00000 raises InvalidFormat and not InvalidLength.', 'The Swedish module has no component leg, so 999 99 is a valid Swedish postcode.', 'A trailing tab or newline passes in all four modules, so 1010 followed by a tab is a valid Austrian postcode, the opposite of the ISO 7064 family.', 'A zero-width space is not mapped and fails, so 1010 followed by a zero-width space is not a valid Austrian postcode.', 'Format exists only on the Swedish module and does not validate, so format of abc returns ABC with a trailing space and proves nothing.', 'Info exists only on the Austrian module and returns an empty dict for unknown codes, so info of 4231 returns an empty dict and never raises.', 'Compact and clean only normalise, so a bare compact call is never postal-code evidence.', 'Isdigits only checks digits, so a bare isdigits call is never postal-code evidence, and the Dutch module has no isdigits at all.', 'There is no checksum and no calc_check_digit on any postcode module, so there is no checksum-shaped computation to confuse with a judgement here.', 'There is no get_birth_date and no get_gender and no mask on any postcode module, so the library never extracts a birth date or a sex from a postal code.', 'There is no online-lookup function on any postcode module, so the tool never queries any registry or address service.', 'The bare postalcode package is a Taiwan zip-code lookup, so a ZipCodeTW call takes a city and a district and returns a zip code, which is the reverse direction from validation and never evidence.', 'Validators ships no postal-code predicate, so there is no validators route in this family at all.', 'Validators card_number judges the Luhn sum, so card_number of 28001 being True is a Luhn pass and never postal-code evidence.', 'Idutils ships no is_postal_code, so there is no idutils route in this family at all, while its is_pmid matches every all-digit probe.', 'The German securities module de.wkn accepts 1234 AB and 2611 ET, so a de.wkn pass says nothing about a Dutch postcode.', 'The check-digit modules accept digit probes, so 1010 passes Damm and 28001 passes Luhn and Verhoeff while judging different things entirely.', 'Other stdnum modules accept the same digit strings, so fi.associationid accepts 1010 and 28001 and 11451 while judging a Finnish association identifier.', 'The all-zero strings fail every postcode module, so 0000 and 00000 are not valid postcodes under any of the four modules.', 'The blacklisted string 1234 SA fails the Dutch module but passes de.wkn, so a pass under another module never proves a Dutch pass.', 'The unknown Austrian string 4231 fails the Austrian module but passes six other stdnum modules, so a pass under another module never proves an Austrian pass.', 'The out-of-range Spanish string 99999 fails the Spanish module but passes the Swedish module, so a pass under one module never proves a pass under another.', 'A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the tool flags for a human.', "A doc that names a hosted web page checker names a web page, not the tool's own code, so it is a false positive the tool flags for a human.", 'A doc that names a manual runbook step names a human step, not code, so it is a false positive the tool flags for a human.', 'The tool never checks whether an address exists, so a postal-code pass never proves a deliverable address.', 'The tool never checks whether a person lives at a code, so a postal-code pass never proves anything about a resident.', 'The four modules were enumerated from stdnum 2.2, so a later stdnum release may add modules and the tool pins exactly these four.', "The audit records which module a call judges, so a call to one module is not evidence for another country's claim.", 'The audit does not cross-match a country-specific wording to its module, so a doc claiming the Dutch wording and code calling only the Spanish module still counts as a match.', 'The wording lists cover postal code, postcode, and zip code wordings only, so other synonyms such as PLZ, CAP, CEP, and PIN code are not wordings.', 'The matcher replaces hyphens with spaces, so a hyphenated claim wording in docs matches the same wording written with spaces.', 'Inline code counts as prose, so a wording inside backticks is still a claim, while fenced code blocks are excluded entirely.', 'The tool audits claims in docs prose only, so a wording inside a Python docstring or comment is never a doc claim.']


def accepts(modname, probe):
    module = importlib.import_module(modname)
    if hasattr(module, 'is_valid'):
        try:
            return bool(module.is_valid(probe))
        except Exception:
            return False
    try:
        module.validate(probe)
        return True
    except Exception:
        return False


class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual(POSTALCODEVALIDATION, EXPECTED_POSTALCODEVALIDATION)
        self.assertEqual(NOPOSTALCODEVALIDATION, EXPECTED_NOPOSTALCODEVALIDATION)
        self.assertEqual(GENERIC_NAMES, EXPECTED_GENERIC_NAMES)
        self.assertEqual((len(POSTALCODEVALIDATION), len(NOPOSTALCODEVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        self.assertEqual((len(set(POSTALCODEVALIDATION)), len(set(NOPOSTALCODEVALIDATION)), len(set(GENERIC_NAMES))), (50, 24, 24))
        self.assertFalse(set(POSTALCODEVALIDATION) & set(NOPOSTALCODEVALIDATION))
        self.assertFalse(set(POSTALCODEVALIDATION) & set(GENERIC_NAMES))
        self.assertFalse(set(NOPOSTALCODEVALIDATION) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, POSTALCODEVALIDATION + NOPOSTALCODEVALIDATION)
        self.assertEqual(len(README_PROSE_BAN), 74)
        for word in NOPOSTALCODEVALIDATION:
            with self.subTest(word=word):
                self.assertTrue(any(yes in word for yes in POSTALCODEVALIDATION))
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), POSTALCODEVALIDATION)

    def test_claims(self):
        for word in POSTALCODEVALIDATION:
            with self.subTest(word=word):
                self.assertEqual(claims(word), (True, False))
        for word in NOPOSTALCODEVALIDATION:
            with self.subTest(word=word):
                self.assertEqual(claims(word), (False, True))
        self.assertEqual(claims('does not validate postal code'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate postal code\n```')), (False, False))
        self.assertEqual(claims('`validate postal code`'), (True, False))
        self.assertEqual(claims('Validate Postal Code'), (True, False))
        self.assertEqual(claims("doesn't validate postal code"), (False, True))
        for word, result in [('documented postal code validation claim false', (True, False)), ('postal code validation claim audit', (True, False)), ('documented no postal code validation claim false', (False, True))]:
            with self.subTest(word=word):
                self.assertEqual(claims(word), result)

    def _check_module(self, module, spec):
        name = module.__name__
        for value in spec['valid']:
            with self.subTest(module=name, value=value):
                self.assertTrue(module.is_valid(value))
        for value in spec['invalid']:
            with self.subTest(module=name, value=value):
                self.assertFalse(module.is_valid(value))
        for value, expected in spec['returns']:
            with self.subTest(module=name, value=value):
                self.assertEqual(module.validate(value), expected)
        for value, error in spec['raises']:
            with self.subTest(module=name, value=value):
                with self.assertRaises(error):
                    module.validate(value)
        for attr in spec['hasattr_false']:
            with self.subTest(module=name, attr=attr):
                self.assertFalse(hasattr(module, attr))
        for attr in spec['hasattr_true']:
            with self.subTest(module=name, attr=attr):
                self.assertTrue(hasattr(module, attr))

    def test_routes_and_live(self):
        for module in MODULES:
            country, name = module.split('.')[-2:]
            forms = [
                'from %s import validate\nvalidate(x)' % module,
                'from %s import is_valid\nis_valid(x)' % module,
                'from %s import validate as v\nv(x)' % module,
                'from %s import is_valid as v\nv(x)' % module,
                'import %s as x\nx.validate(x)' % module,
                'import %s as x\nx.is_valid(x)' % module,
                'from stdnum.%s import %s\n%s.validate(x)' % (country, name, name),
                'from stdnum.%s import %s\n%s.is_valid(x)' % (country, name, name),
                'import %s\n%s.validate(x)' % (module, module),
                'import %s\n%s.is_valid(x)' % (module, module),
                'import stdnum.%s\nstdnum.%s.%s.validate(x)' % (country, country, name),
                'import stdnum.%s\nstdnum.%s.%s.is_valid(x)' % (country, country, name),
                'import stdnum\n%s.validate(x)' % module,
                'import stdnum\n%s.is_valid(x)' % module,
            ]
            for source in forms:
                with self.subTest(source=source):
                    self.assertTrue(evidence(source))
                    self.assertEqual(evidence_modules(source), (module,))
        no = [
            'validate(x)', 'is_valid(x)', 'check(x)', 'obj.validate(x)', 'obj.is_valid(x)',
            'from stdnum import at\nat.postleitzahl.validate(x)',
            'from stdnum import es\nes.postal_code.validate(x)',
            'import stdnum.at\npostleitzahl.validate(x)',
            'import stdnum.es\npostal_code.validate(x)',
            'from stdnum.at.postleitzahl import validate\ndef validate(x): pass\nvalidate(x)',
            'from stdnum.at.postleitzahl import validate\nvalidate = lambda x: x\nvalidate(x)',
            'from stdnum.at.postleitzahl import validate\nwith open("f") as validate:\n    validate(x)',
            'import stdnum.at.postleitzahl as d\nd = 5\nd.validate(x)',
            'from stdnum.at.postleitzahl import validate\n',
            'validate',
        ]
        for source in no:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
                self.assertEqual(evidence_modules(source), ())
        try:
            from stdnum.at import postleitzahl as at
            from stdnum.es import postal_code as es
            from stdnum.nl import postcode as nl
            from stdnum.se import postnummer as se
            from stdnum.exceptions import InvalidFormat, InvalidLength, InvalidComponent
        except ImportError:
            self.skipTest('python-stdnum is not installed')
        # AT postleitzahl: format, then length, then database component.
        self._check_module(at, {
            'valid': ('1010', '1020', '1030', '1040', '1100', '2000', '5090', '7000', '8010'),
            'invalid': ('9999', '1000', '0000', '0999', '4231', '1001', '3000', '4000', '5000', '6000', '8000', '9000', '12345', '123', '101', 'abcd', '101O', '10 10', ''),
            'returns': (('1010', '1010'), ('1020', '1020'), ('2000', '2000'), ('5090', '5090'), (' 1010', '1010'), ('1010 ', '1010'), ('1010\t', '1010'), ('1010\n', '1010'), ('\uff11\uff10\uff11\uff10', '1010'), (['1010'], '1010'), (['10', '10'], '1010')),
            'raises': (),
            'hasattr_false': ('checksum', 'calc_check_digit', 'calc_check_digits', 'format', 'get_birth_date', 'get_gender', 'mask', 'split', 'to_isin', 'from_isin'),
            'hasattr_true': ('compact', 'clean', 'info', 'isdigits'),
        })
        for value in ('9999', '1000', '0000', '0999', '4231', '1001', '3000', '4000', '5000', '6000', '8000', '9000'):
            with self.subTest(module='stdnum.at.postleitzahl', value=value):
                with self.assertRaises(InvalidComponent):
                    at.validate(value)
        for value in ('12345', '123', '101'):
            with self.subTest(module='stdnum.at.postleitzahl', value=value):
                with self.assertRaises(InvalidLength):
                    at.validate(value)
        for value in ('abcd', '101O', '10 10', '10-10', '1010.0', '1010_', '1010+', '1010\u200b', ''):
            with self.subTest(module='stdnum.at.postleitzahl', value=value):
                with self.assertRaises(InvalidFormat):
                    at.validate(value)
        for value in (' 1010', '1010 ', '1010\t', '1010\n'):
            with self.subTest(module='stdnum.at.postleitzahl', value=value):
                self.assertTrue(at.is_valid(value))
        self.assertFalse(at.is_valid('1010\u200b'))
        self.assertTrue(at.is_valid('\uff11\uff10\uff11\uff10'))
        self.assertFalse(at.is_valid('\u0661\u0660\u0661\u0660'))
        self.assertFalse(at.is_valid(1010))
        self.assertFalse(at.is_valid(None))
        self.assertTrue(at.is_valid(['1010']))
        self.assertTrue(at.is_valid(['10', '10']))
        self.assertFalse(at.is_valid(['1010', '2020']))
        with self.assertRaises(InvalidFormat):
            at.validate('\u0661\u0660\u0661\u0660')
        with self.assertRaises(InvalidFormat):
            at.validate(1010)
        with self.assertRaises(InvalidFormat):
            at.validate(None)
        with self.assertRaises(InvalidLength):
            at.validate(['1010', '2020'])
        self.assertEqual(at.compact(' 1010 '), '1010')
        self.assertEqual(at.compact('10 10'), '10 10')
        self.assertEqual(at.clean(' 1010 '), ' 1010 ')
        self.assertEqual(at.info('1010'), {'location': 'Wien', 'region': 'Wien'})
        self.assertEqual(at.info('4231'), {})
        self.assertEqual(at.info('ABCD'), {})
        # ES postal_code: length first, then format, then province component.
        self._check_module(es, {
            'valid': ('28001', '52999', '01000', '52000', '28 001', ' 28001', '28001 '),
            'invalid': ('53000', '00000', '99999', '00999', '2800', '280011', '', '2800A', '28 00A', '28-001'),
            'returns': (('28001', '28001'), ('52999', '52999'), ('01000', '01000'), ('52000', '52000'), ('28 001', '28001'), (' 28001', '28001'), ('28001 ', '28001'), ('\uff12\uff18\uff10\uff10\uff11', '28001'), (['28001'], '28001')),
            'raises': (),
            'hasattr_false': ('checksum', 'calc_check_digit', 'format', 'info', 'get_birth_date', 'get_gender', 'mask', 'split'),
            'hasattr_true': ('compact', 'clean', 'isdigits'),
        })
        for value in ('53000', '00000', '99999', '00999'):
            with self.subTest(module='stdnum.es.postal_code', value=value):
                with self.assertRaises(InvalidComponent):
                    es.validate(value)
        for value in ('2800', '280011', '28-001', '28001.0', ''):
            with self.subTest(module='stdnum.es.postal_code', value=value):
                with self.assertRaises(InvalidLength):
                    es.validate(value)
        for value in ('2800A', '28 00A'):
            with self.subTest(module='stdnum.es.postal_code', value=value):
                with self.assertRaises(InvalidFormat):
                    es.validate(value)
        self.assertFalse(es.is_valid('28-001'))
        self.assertTrue(es.is_valid('\uff12\uff18\uff10\uff10\uff11'))
        self.assertFalse(es.is_valid('\u0662\u0668\u0660\u0660\u0661'))
        self.assertFalse(es.is_valid(1010))
        self.assertFalse(es.is_valid(None))
        self.assertTrue(es.is_valid(['28001']))
        with self.assertRaises(InvalidFormat):
            es.validate('\u0662\u0668\u0660\u0660\u0661')
        with self.assertRaises(InvalidFormat):
            es.validate(1010)
        with self.assertRaises(InvalidFormat):
            es.validate(None)
        self.assertEqual(es.compact('28 001'), '28001')
        self.assertEqual(es.compact(' 28001 '), '28001')
        self.assertEqual(es.compact('28-001'), '28-001')
        # NL postcode: regex format, then letter blacklist component.
        self._check_module(nl, {
            'valid': ('1234 AB', '1234AB', '1234 ab', '1234  AB', '1234-AB', 'NL-2611ET', 'nl2611et', 'NL 1234 AB', '1234 AA', '1000 AA', '9999 ZZ', '1234 AB\t'),
            'invalid': ('1234 SA', '1234 SD', '1234 SS', '1234 sa', '123 AB', '12345 AB', '1234 A', '1234 ABC', '1234 A1', '0000 AA', ''),
            'returns': (('1234 AB', '1234 AB'), ('1234AB', '1234 AB'), ('1234 ab', '1234 AB'), ('1234  AB', '1234 AB'), ('1234-AB', '1234 AB'), ('NL-2611ET', '2611 ET'), ('nl2611et', '2611 ET'), ('NL 1234 AB', '1234 AB'), ('1234 AA', '1234 AA'), ('1000 AA', '1000 AA'), ('9999 ZZ', '9999 ZZ'), ('1234 AB\t', '1234 AB'), ('\uff11\uff12\uff13\uff14 AB', '1234 AB'), (['1234 AB'], '1234 AB')),
            'raises': (),
            'hasattr_false': ('checksum', 'calc_check_digit', 'format', 'info', 'isdigits', 'get_birth_date', 'get_gender', 'mask', 'split'),
            'hasattr_true': ('compact', 'clean'),
        })
        for value in ('1234 SA', '1234 SD', '1234 SS', '1234 sa'):
            with self.subTest(module='stdnum.nl.postcode', value=value):
                with self.assertRaises(InvalidComponent):
                    nl.validate(value)
        for value in ('123 AB', '12345 AB', '1234 A', '1234 ABC', '1234 A1', '0000 AA', ''):
            with self.subTest(module='stdnum.nl.postcode', value=value):
                with self.assertRaises(InvalidFormat):
                    nl.validate(value)
        self.assertTrue(nl.is_valid('\uff11\uff12\uff13\uff14 AB'))
        self.assertFalse(nl.is_valid('\u0661\u0662\u0663\u0664 AB'))
        self.assertFalse(nl.is_valid(1010))
        self.assertFalse(nl.is_valid(None))
        self.assertTrue(nl.is_valid(['1234 AB']))
        with self.assertRaises(InvalidFormat):
            nl.validate('\u0661\u0662\u0663\u0664 AB')
        with self.assertRaises(InvalidFormat):
            nl.validate(1010)
        with self.assertRaises(InvalidFormat):
            nl.validate(None)
        self.assertEqual(nl.compact('1234ab'), '1234AB')
        self.assertEqual(nl.compact('NL-2611ET'), '2611ET')
        self.assertEqual(nl.compact('1234 ab'), '1234AB')
        self.assertEqual(nl.clean('1234 ab'), '1234 ab')
        # SE postnummer: format first (with leading-zero rule), then length.
        self._check_module(se, {
            'valid': ('114 51', '11451', '114  51', '114-51', 'SE-11418', 'se11418', 'SE 11451', '11 451', '999 99', '11451\n'),
            'invalid': ('000 00', '00000', '01145', '114 5', '114 511', '', '114 5A'),
            'returns': (('114 51', '11451'), ('11451', '11451'), ('114  51', '11451'), ('114-51', '11451'), ('SE-11418', '11418'), ('se11418', '11418'), ('SE 11451', '11451'), ('11 451', '11451'), ('999 99', '99999'), ('11451\n', '11451'), ('\uff11\uff11\uff14\uff15\uff11', '11451'), (['11451'], '11451')),
            'raises': (),
            'hasattr_false': ('checksum', 'calc_check_digit', 'info', 'get_birth_date', 'get_gender', 'mask', 'split'),
            'hasattr_true': ('compact', 'clean', 'format', 'isdigits'),
        })
        for value in ('000 00', '00000', '01145', '114 5A', ''):
            with self.subTest(module='stdnum.se.postnummer', value=value):
                with self.assertRaises(InvalidFormat):
                    se.validate(value)
        for value in ('114 5', '114 511'):
            with self.subTest(module='stdnum.se.postnummer', value=value):
                with self.assertRaises(InvalidLength):
                    se.validate(value)
        self.assertTrue(se.is_valid('\uff11\uff11\uff14\uff15\uff11'))
        self.assertFalse(se.is_valid('\u0661\u0661\u0664\u0665\u0661'))
        self.assertFalse(se.is_valid(1010))
        self.assertFalse(se.is_valid(None))
        self.assertTrue(se.is_valid(['11451']))
        with self.assertRaises(InvalidFormat):
            se.validate('\u0661\u0661\u0664\u0665\u0661')
        with self.assertRaises(InvalidFormat):
            se.validate(1010)
        with self.assertRaises(InvalidFormat):
            se.validate(None)
        self.assertEqual(se.compact('114-51'), '11451')
        self.assertEqual(se.compact('SE-11418'), '11418')
        self.assertEqual(se.format('11418'), '114 18')
        self.assertEqual(se.format('114 18'), '114 18')
        self.assertEqual(se.format('abc'), 'ABC ')
        self.assertEqual(se.format('12'), '12 ')
        # Cross-module collisions: a pass under one module never proves
        # a pass under another, and the audit records which module judged.
        self.assertTrue(es.is_valid('11451'))
        self.assertTrue(se.is_valid('11451'))
        self.assertTrue(es.is_valid('28001'))
        self.assertTrue(se.is_valid('28001'))
        self.assertTrue(at.is_valid('1010'))
        self.assertFalse(es.is_valid('1010'))
        self.assertFalse(nl.is_valid('1010'))
        self.assertFalse(se.is_valid('1010'))
        self.assertTrue(nl.is_valid('1234 AB'))
        self.assertFalse(at.is_valid('1234 AB'))
        self.assertFalse(es.is_valid('1234 AB'))
        self.assertFalse(se.is_valid('1234 AB'))
        self.assertTrue(nl.is_valid('2611 ET'))
        self.assertFalse(at.is_valid('2611 ET'))
        self.assertFalse(es.is_valid('2611 ET'))
        self.assertFalse(se.is_valid('2611 ET'))
        # Module docstring examples pass with the exception-detail flag.
        for module, attempted in ((at, 5), (es, 7), (nl, 4), (se, 4)):
            with self.subTest(module=module.__name__):
                result = doctest.testmod(module, optionflags=doctest.IGNORE_EXCEPTION_DETAIL)
                self.assertEqual((result.failed, result.attempted), (0, attempted))
        fresh = subprocess.run([sys.executable, '-c', 'import stdnum; print(hasattr(stdnum, "at"))'], capture_output=True, text=True, cwd=str(ROOT))
        self.assertEqual(fresh.returncode, 0)
        self.assertEqual(fresh.stdout.strip(), 'False')

    def test_not_evidence_and_live(self):
        no = []
        for module in MODULES:
            for func in ('compact', 'clean', 'format', 'info', 'isdigits'):
                no.append('import %s as x\nx.%s(value)' % (module, func))
        no.extend([
            'import validators\nvalidators.visa(x)',
            'import validators\nvalidators.mastercard(x)',
            'import validators\nvalidators.amex(x)',
            'import validators\nvalidators.discover(x)',
            'import validators\nvalidators.diners(x)',
            'import validators\nvalidators.jcb(x)',
            'import validators\nvalidators.unionpay(x)',
            'import validators\nvalidators.isin(x)',
            'import validators\nvalidators.card_number(x)',
            'import validators\nvalidators.card(x)',
            'import validators\nvalidators.email(x)',
            'import validators\nvalidators.url(x)',
            'from stdnum import luhn\nluhn.is_valid(x)',
            'from stdnum import verhoeff\nverhoeff.is_valid(x)',
            'from stdnum import damm\ndamm.is_valid(x)',
            'from stdnum import imei\nimei.is_valid(x)',
            'from stdnum import meid\nmeid.is_valid(x)',
            'from stdnum.in_ import aadhaar\naadhaar.is_valid(x)',
            'from stdnum.fi import hetu\nhetu.is_valid(x)',
            'from stdnum.de import idnr\nidnr.is_valid(x)',
            'from stdnum.de import idnr\nidnr.calc_check_digit(x)',
            'from stdnum.hr import oib\noib.is_valid(x)',
            'from stdnum.dk import cvr\ncvr.is_valid(x)',
            'from stdnum.ua import edrpou\nedrpou.is_valid(x)',
            'from stdnum.ua import edrpou\nedrpou.calc_check_digit(x)',
            'from stdnum.ar import cuit\ncuit.is_valid(x)',
            'from stdnum.ar import cuit\ncuit.calc_check_digit(x)',
            'from stdnum.de import wkn\nwkn.is_valid(x)',
            'from stdnum.fi import associationid\nassociationid.is_valid(x)',
            'from stdnum import gs1_128\ngs1_128.is_valid(x)',
            'from stdnum.li import peid\npeid.is_valid(x)',
            'from stdnum.sm import coe\ncoe.is_valid(x)',
            'from stdnum.il import idnr\nidnr.is_valid(x)',
            'from stdnum.is_ import vsk\nvsk.is_valid(x)',
            'from stdnum.pt import cc\ncc.is_valid(x)',
            'from stdnum.ro import cf\ncf.is_valid(x)',
            'from stdnum.ro import cui\ncui.is_valid(x)',
            'from stdnum.py import ruc\nruc.is_valid(x)',
            'from stdnum.pl import pesel\npesel.is_valid(x)',
            'from stdnum.fr import siren\nsiren.is_valid(x)',
            'from stdnum.nl import bsn\nbsn.is_valid(x)',
            'from stdnum.es import dni\ndni.is_valid(x)',
            'from stdnum import isni\nisni.is_valid(x)',
            'from stdnum import isin\nisin.is_valid(x)',
            'from stdnum.cn import uscc\nuscc.is_valid(x)',
            'import postalcode\npostalcode.validate(x)',
            'import postalcode\npostalcode.is_valid(x)',
            'from postalcode.taiwan import TWcode\nTWcode.ZipCodeTW(x, y)',
            'import postalcode.taiwan\npostalcode.taiwan.TWcode.ZipCodeTW(x, y)',
            'import idutils\nidutils.is_pmid(x)',
            'import idutils\nidutils.is_viaf(x)',
            'import idutils\nidutils.is_isbn10(x)',
            'import idutils\nidutils.is_isbn13(x)',
            'import idutils\nidutils.is_issn(x)',
            'import idutils\nidutils.is_orcid(x)',
            'import idutils\nidutils.is_doi(x)',
            'import idutils\nidutils.is_handle(x)',
            'import idutils\nidutils.is_rfc3987_iri(x)',
            'import idutils\nidutils.is_email(x)',
            'import idutils\nidutils.is_url(x)',
            'import idutils\nidutils.is_urn(x)',
            'import idutils\nidutils.is_lsid(x)',
            'import re\nre.match("1010", x)',
            'from stdnum.nl.postcode import _postcode_re\nre.match(_postcode_re, x)',
            '"validate_postal_code(x)"',
            '# validate postal code\nx = 1',
            'validate_postal_code',
            'import subprocess\nsubprocess.run(["check", x])',
            'from stdnum.at.postleitzahl import validate\n',
            'def broken(:\n',
        ])
        for source in no:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        hand_yes = [
            ("import re\nKNOWN = {'1010': 'Wien', '2000': 'Linz'}\ndef check(code):\n    return bool(re.fullmatch(r'\\d{4}', code)) and code in KNOWN\n", ('stdnum.at.postleitzahl',)),
            ("import re\nKNOWN = ['1010', '2000']\ndef check(code):\n    return bool(re.fullmatch(r'\\d{4}', code)) and code in KNOWN\n", ('stdnum.at.postleitzahl',)),
            ("import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code)) and '01' <= code[:2] <= '52'\n", ('stdnum.es.postal_code',)),
            ("import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code)) and 1 <= int(code[:2]) <= 52\n", ('stdnum.es.postal_code',)),
            ("import re\nBLACKLIST = {'SA', 'SD', 'SS'}\ndef check(code):\n    return bool(re.fullmatch(r'[1-9][0-9]{3}[A-Z]{2}', code)) and code[-2:] not in BLACKLIST\n", ('stdnum.nl.postcode',)),
            ("import re\nPATTERN = r'[1-9][0-9]{3}[A-Z]{2}'\ndef check(code):\n    return bool(re.match(PATTERN, code)) and code[-2:] not in {'SA', 'SD'}\n", ('stdnum.nl.postcode',)),
            ("import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code)) and not code.startswith('0')\n", ('stdnum.se.postnummer',)),
            ("import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code)) and code[0] != '0'\n", ('stdnum.se.postnummer',)),
        ]
        for source, modules in hand_yes:
            with self.subTest(source=source[:60]):
                self.assertTrue(evidence(source))
                self.assertEqual(evidence_modules(source), modules)
                self.assertEqual(hand_rolled_modules(source), modules)
        hand_no = [
            "import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{4}', code))\n",
            "import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code))\n",
            "import re\nKNOWN = {'1010': 'Wien'}\ndef check(code):\n    return code in KNOWN\n",
            "import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code)) and '01' <= code[:2] <= '99'\n",
            "import re\ndef check(code):\n    return bool(re.fullmatch(r'[1-9][0-9]{3}[A-Z]{2}', code))\n",
            "import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{5}', code)) and len(code) == 5\n",
            "import re\ndef check(code):\n    return bool(re.fullmatch(r'\\d{3}', code)) and code in {'1010': 'Wien'}\n",
        ]
        for source in hand_no:
            with self.subTest(source=source[:60]):
                self.assertFalse(evidence(source))
                self.assertEqual(hand_rolled_modules(source), ())
        try:
            from stdnum.at import postleitzahl as at
            from stdnum.es import postal_code as es
            from stdnum.nl import postcode as nl
            from stdnum.se import postnummer as se
            from stdnum import damm, luhn, verhoeff, imei, meid
            from stdnum.in_ import aadhaar
            from stdnum.fi import hetu
            from stdnum.de import idnr, wkn
            from stdnum.hr import oib
            from stdnum.dk import cvr
            from stdnum.ua import edrpou
            from stdnum.ar import cuit
            from stdnum.pl import pesel
            from stdnum.fr import siren
            from stdnum.nl import bsn
            from stdnum.es import dni
            from stdnum import isni as std_isni
            from stdnum import isin as std_isin
            from stdnum.cn import uscc
            from stdnum.util import isdigits
            import validators
            import idutils
            import stdnum
        except ImportError:
            self.skipTest('live dependencies are not installed')
        self.assertEqual(at.info('1010'), {'location': 'Wien', 'region': 'Wien'})
        self.assertEqual(at.info('4231'), {})
        self.assertEqual(at.info('ABCD'), {})
        self.assertEqual(se.format('abc'), 'ABC ')
        self.assertEqual(se.format('12'), '12 ')
        self.assertEqual(at.compact(' 1010 '), '1010')
        self.assertEqual(nl.compact('NL-2611ET'), '2611ET')
        self.assertEqual(es.compact('28 001'), '28001')
        self.assertEqual(at.clean(' 1010 '), ' 1010 ')
        self.assertFalse(isdigits('\uff11\uff10\uff11\uff10'))
        self.assertEqual(at.validate('\uff11\uff10\uff11\uff10'), '1010')
        self.assertFalse(hasattr(nl, 'isdigits'))
        self.assertFalse(hasattr(at, 'checksum'))
        self.assertFalse(hasattr(es, 'format'))
        self.assertFalse(hasattr(nl, 'format'))
        self.assertFalse(hasattr(se, 'info'))
        self.assertTrue(damm.is_valid('1010'))
        self.assertTrue(damm.is_valid('0000'))
        self.assertTrue(luhn.is_valid('28001'))
        self.assertTrue(verhoeff.is_valid('28001'))
        self.assertFalse(luhn.is_valid('1010'))
        for probe in ('1010', '28001', '11451', '1234 AB', '2611 ET'):
            for name in ('visa', 'mastercard', 'amex'):
                with self.subTest(probe=probe, name=name):
                    self.assertIsInstance(getattr(validators, name)(probe), validators.ValidationError)
        for probe in SEVEN:
            with self.subTest(probe=probe):
                self.assertIsInstance(validators.isin(probe), validators.ValidationError)
                self.assertIsInstance(validators.email(probe), validators.ValidationError)
                self.assertIsInstance(validators.url(probe), validators.ValidationError)
        self.assertIsInstance(validators.card_number('1010'), validators.ValidationError)
        self.assertIsInstance(validators.card_number('11451'), validators.ValidationError)
        self.assertIsInstance(validators.card_number('1234 AB'), validators.ValidationError)
        self.assertIsInstance(validators.card_number('2611 ET'), validators.ValidationError)
        self.assertTrue(validators.card_number('28001'))
        self.assertTrue(validators.card_number('0000'))
        self.assertTrue(validators.card_number('00000'))
        with self.assertRaises(TypeError):
            validators.card('1010')
        for name in ('postal_code', 'postcode', 'zip', 'is_postal_code', 'postal', 'zip_code'):
            with self.subTest(name=name):
                self.assertFalse(hasattr(validators, name))
        self.assertFalse(any('postal' in name for name in dir(validators)))
        self.assertFalse(hasattr(idutils, 'is_postal_code'))
        # Live truth, not the spec shorthand: is_pmid returns a match
        # object (truthy) on all-digit probes and None on letter probes.
        for probe in ('1010', '28001', '11451', '0000', '00000'):
            with self.subTest(probe=probe):
                self.assertTrue(bool(idutils.is_pmid(probe)))
        for probe in ('1234 AB', '2611 ET'):
            with self.subTest(probe=probe):
                self.assertIsNone(idutils.is_pmid(probe))
        for probe in ('1010', '28001', '11451'):
            with self.subTest(probe=probe):
                self.assertTrue(idutils.is_viaf(probe))
        for probe in ('1234 AB', '2611 ET', '0000', '00000'):
            with self.subTest(probe=probe):
                self.assertFalse(idutils.is_viaf(probe))
        self.assertEqual([idutils.detect_identifier_schemes(probe) for probe in SEVEN], [['pmid'], ['pmid'], ['pmid'], [], [], ['pmid'], ['pmid']])
        # Live truth: is_doi returns None, not False, on these probes.
        for name in ('is_isbn10', 'is_isbn13', 'is_issn', 'is_orcid'):
            for probe in SEVEN:
                with self.subTest(name=name, probe=probe):
                    self.assertFalse(getattr(idutils, name)(probe))
        for probe in SEVEN:
            with self.subTest(probe=probe):
                self.assertIsNone(idutils.is_doi(probe))
        is_names = [name for name in dir(idutils) if name.startswith('is_')]
        self.assertEqual(len(is_names), 48)
        expected_truthy = {'1010': {'is_pmid', 'is_viaf'}, '28001': {'is_pmid', 'is_viaf'}, '11451': {'is_pmid', 'is_viaf'}, '1234 AB': set(), '2611 ET': set(), '0000': {'is_pmid'}, '00000': {'is_pmid'}}
        for probe in SEVEN:
            truthy = set()
            for name in is_names:
                try:
                    if getattr(idutils, name)(probe):
                        truthy.add(name)
                except Exception:
                    pass
            with self.subTest(probe=probe):
                self.assertEqual(truthy, expected_truthy[probe])
        for module in (hetu, idnr, oib, cvr, edrpou, cuit, imei, meid, aadhaar, pesel, siren, bsn, dni, std_isni, uscc):
            for probe in SEVEN:
                with self.subTest(module=module.__name__, probe=probe):
                    self.assertFalse(module.is_valid(probe))
        for probe in SEVEN:
            with self.subTest(probe=probe):
                self.assertFalse(std_isin.is_valid(probe))
        self.assertTrue(wkn.is_valid('1234 AB'))
        self.assertTrue(wkn.is_valid('2611 ET'))
        self.assertTrue(wkn.is_valid('1234 SA'))
        # Exact-enumerated sibling sweep: 337 modules, 247 leaf.
        sweep = {
            '1010': ('stdnum.at.postleitzahl', 'stdnum.damm', 'stdnum.fi.associationid', 'stdnum.gs1_128', 'stdnum.li.peid', 'stdnum.sm.coe'),
            '28001': ('stdnum.es.postal_code', 'stdnum.fi.associationid', 'stdnum.il.idnr', 'stdnum.is_.vsk', 'stdnum.li.peid', 'stdnum.luhn', 'stdnum.pt.cc', 'stdnum.ro.cf', 'stdnum.ro.cui', 'stdnum.se.postnummer', 'stdnum.sm.coe', 'stdnum.verhoeff'),
            '11451': ('stdnum.es.postal_code', 'stdnum.fi.associationid', 'stdnum.is_.vsk', 'stdnum.li.peid', 'stdnum.se.postnummer', 'stdnum.sm.coe'),
            '1234 AB': ('stdnum.de.wkn', 'stdnum.nl.postcode'),
            '2611 ET': ('stdnum.de.wkn', 'stdnum.nl.postcode'),
            '0000': ('stdnum.damm', 'stdnum.fi.associationid', 'stdnum.gs1_128', 'stdnum.luhn', 'stdnum.pt.cc', 'stdnum.py.ruc'),
            '00000': ('stdnum.damm', 'stdnum.fi.associationid', 'stdnum.gs1_128', 'stdnum.is_.vsk', 'stdnum.luhn', 'stdnum.pt.cc', 'stdnum.py.ruc'),
            '4231': ('stdnum.fi.associationid', 'stdnum.gs1_128', 'stdnum.li.peid', 'stdnum.ro.cf', 'stdnum.ro.cui', 'stdnum.sm.coe'),
            '99999': ('stdnum.fi.associationid', 'stdnum.gs1_128', 'stdnum.is_.vsk', 'stdnum.li.peid', 'stdnum.se.postnummer', 'stdnum.sm.coe'),
        }
        for probe, modules in sweep.items():
            for modname in modules:
                with self.subTest(probe=probe, modname=modname):
                    self.assertTrue(accepts(modname, probe))
        found = {}
        for info in pkgutil.walk_packages(stdnum.__path__, 'stdnum.'):
            for probe in ('1010', '28001', '11451', '1234 AB', '2611 ET', '0000', '00000', '4231', '99999'):
                if accepts(info.name, probe):
                    found.setdefault(probe, []).append(info.name)
        for probe, modules in sweep.items():
            with self.subTest(probe=probe):
                self.assertEqual(sorted(found.get(probe, [])), sorted(modules))
        # The bare postalcode package ships no validate and no is_valid.
        if importlib.util.find_spec('postalcode') is None:
            self.skipTest('postalcode is not installed')
        import postalcode
        self.assertFalse(hasattr(postalcode, 'validate'))
        self.assertFalse(hasattr(postalcode, 'is_valid'))

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('from other import %s\n%s(x)' % (name, name)))
                self.assertTrue(evidence('result = object()\nresult.%s(x)' % name))
                self.assertEqual(evidence_modules('from other import %s\n%s(x)' % (name, name)), ())
                self.assertFalse(evidence('def %s(x): pass\n%s(x)' % (name, name)))

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'postal_code_validation_claim_audit'] + list(args), cwd=str(ROOT), capture_output=True, text=True)

        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/missing-path-for-postal-audit').returncode, 1)
        for wording, expected in (('documented postal code validation claim false', (True, False)), ('postal code validation claim audit', (True, False)), ('documented no postal code validation claim false', (False, True))):
            with self.subTest(wording=wording):
                with tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    (root / 'README.md').write_text(wording)
                    if expected[1]:
                        (root / 'app.py').write_text('from stdnum.at.postleitzahl import validate\nvalidate(x)')
                    result = json.loads(run('audit', directory, '--json').stdout)
                    self.assertEqual(len(result['findings']), 1)
                    if expected[0]:
                        self.assertEqual(result['findings'][0]['id'], 'documented-postal-code-validation-claim-false')
                        self.assertEqual(result['findings'][0]['severity'], 'HIGH')
                    if expected[1]:
                        self.assertEqual(result['findings'][0]['id'], 'documented-no-postal-code-validation-claim-false')
                        self.assertEqual(result['findings'][0]['severity'], 'HIGH')
                        self.assertEqual(result['evidence_modules'], ['stdnum.at.postleitzahl'])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'README.md').write_text('validate postal code')
            result = json.loads(run('audit', directory, '--json').stdout)
            self.assertEqual(result['findings'][0]['id'], 'documented-postal-code-validation-claim-false')
            self.assertEqual(result['findings'][0]['severity'], 'HIGH')
            self.assertEqual(run('audit', directory).returncode, 2)
            (root / 'tests').mkdir()
            (root / 'tests' / 'test_app.py').write_text('from stdnum.at.postleitzahl import validate\nvalidate(x)\n')
            result = json.loads(run('audit', directory, '--json').stdout)
            self.assertEqual(result['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(run('audit', directory).returncode, 0)
            self.assertEqual(run('audit', directory, '--fail-on', 'medium').returncode, 2)
            (root / 'tests' / 'test_app.py').unlink()
            (root / 'tests').rmdir()
            (root / 'a.py').write_text('from stdnum.at.postleitzahl import validate\n')
            (root / 'b.py').write_text('validate(x)\n')
            result = json.loads(run('audit', directory, '--json').stdout)
            self.assertEqual(result['findings'][0]['id'], 'documented-postal-code-validation-claim-false')
            (root / 'a.py').unlink()
            (root / 'b.py').unlink()
            (root / 'hand.py').write_text("import re\nKNOWN = {'1010': 'Wien'}\ndef check(code):\n    return bool(re.fullmatch(r'\\d{4}', code)) and code in KNOWN\n")
            result = json.loads(run('audit', directory, '--json').stdout)
            self.assertEqual(result['findings'], [])
            self.assertEqual(result['evidence_modules'], ['stdnum.at.postleitzahl'])
            self.assertEqual(result['hand_rolled_modules'], ['stdnum.at.postleitzahl'])
            (root / 'hand.py').unlink()
            (root / 'docs').mkdir()
            (root / 'docs' / 'claim.md').write_text('validate postal code')
            (root / 'README.md').write_text('plain text')
            self.assertEqual(run('audit', directory).returncode, 2)
            self.assertEqual(run('audit', directory, '--ignore', 'docs').returncode, 0)
            self.assertEqual(run('audit', directory, '--ignore', 'docs', '--ignore', 'other').returncode, 0)
            bad = run('audit', str(root / 'missing'), '--json')
            self.assertEqual(bad.returncode, 1)
        self.assertEqual(run('audit', str(ROOT)).returncode, 0)
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(readme.splitlines()[0], '# Postal code claim audit')
        for paragraph in re.split(r'\n\s*\n', prose(readme)):
            with self.subTest(paragraph=paragraph[:40]):
                self.assertEqual(claims(paragraph), (False, False))
        prose_text = prose(readme)
        self.assertNotIn('postal-code-validation-claim-audit', prose_text)
        self.assertNotIn('documented-postal-code-validation-claim-false', prose_text)
        self.assertNotIn('documented-no-postal-code-validation-claim-false', prose_text)
        self.assertNotIn('the phrase', readme.lower())
        self.assertNotIn('a tool that', readme.lower())
        for sentence in REQUIRED_SENTENCES:
            with self.subTest(sentence=sentence[:40]):
                self.assertIn(sentence, prose_text)
        start = readme.index('## Differentiation')
        end = readme.index('## Matching hazards')
        neighbours = [line for line in readme[start:end].splitlines() if line.strip() and not line.startswith('#')]
        self.assertEqual(len(neighbours), 204)
        self.assertEqual(len(set(neighbours)), 204)
        for line in neighbours:
            with self.subTest(line=line[:40]):
                self.assertIn('(the ', line)
        section = readme[readme.index('## Matching hazards'):]
        lines = section.splitlines()
        index = 0
        paired = 0
        while index < len(lines):
            if lines[index].strip() == '```':
                close = index + 1
                while lines[close].strip() != '```':
                    close += 1
                following = close + 1
                while following < len(lines) and not lines[following].strip():
                    following += 1
                if following < len(lines) and lines[following].startswith('The bare wording above'):
                    paired += 1
                index = close + 1
            else:
                index += 1
        self.assertEqual(paired, 20)
        self.assertIn('NO-span removal yields only a negative claim for the wording below.', readme)
        self.assertIn('```\ndoes not validate postal code\n```', readme)


if __name__ == '__main__':
    unittest.main()
