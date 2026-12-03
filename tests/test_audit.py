import contextlib
import datetime
import importlib
import io
import json
import random
import tempfile
import unittest
from pathlib import Path
from dk_cvr_validation_claim_audit.audit import audit, claims, evidence, main, prose
from dk_cvr_validation_claim_audit.phrases import CVRVALIDATION as YES, NOTCVRVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

FULLWIDTH = '\uff11\uff13\uff15\uff18\uff15\uff16\uff12\uff18'
LIVE = [0]
WEIGHTS = (2, 7, 6, 5, 4, 3, 2, 1)
PHRASE_HAZARDS = ('validate cvr', 'cvr validation', 'cvr validator', 'cvr check',
                  'check cvr', 'verify cvr', 'cvr verification', 'validate cvr number',
                  'cvr number validation', 'valid cvr', 'cvr is valid', 'cvr is invalid',
                  'cvr validity', 'cvr format validation', 'validate cvr format',
                  'cvr number check', 'check cvr number', 'verify cvr number',
                  'validate cvr number format', 'cvr number is valid')


def tearDownModule():
    print('LIVE SUBTESTS EXECUTED: ' + str(LIVE[0]))


class Tests(unittest.TestCase):
    def live(self, **kw):
        LIVE[0] += 1
        return self.subTest(**kw)

    def test_lists(self):
        for seq, n in ((YES, 50), (NO, 24), (NAMES, 24)):
            self.assertEqual(len(set(seq)), n)
        self.assertEqual(len(README_PROSE_BAN), 74)
        self.assertEqual(list(README_PROSE_BAN), list(YES) + list(NO))
        self.assertFalse(set(YES) & set(NO) or set(YES) & set(NAMES) or set(NO) & set(NAMES))
        for name in NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertTrue(any(x in phrase for x in YES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims('documented cvr validation claim false'), (True, False))
        self.assertEqual(claims('dk cvr validation claim audit'), (True, False))
        self.assertEqual(claims('documented no cvr validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate cvr\n```')), (False, False))
        self.assertTrue(claims(prose('`validate cvr`'))[0])
        self.assertEqual(claims('does not validate cvr'), (False, True))
        self.assertEqual(claims('does not validate cvr number'), (False, True))
        self.assertEqual(claims('no cvr validation'), (False, True))
        self.assertEqual(claims('cvr'), (False, False))
        self.assertEqual(claims('cvr number'), (False, False))

    def test_routes_and_live(self):
        for mod in ('cvr', 'vat'):
            for source in ('from stdnum.dk.' + mod + ' import validate as v\nv(x)',
                           'import stdnum.dk.' + mod + ' as v\nv.is_valid(x)',
                           'from stdnum.dk import ' + mod + '\n' + mod + '.validate(x)'):
                with self.subTest(source=source):
                    self.assertTrue(evidence(source))
        for source in ('from stdnum.dk.cvr import validate\nvalidate(x)',
                       'from stdnum.dk.cvr import is_valid\nis_valid(x)',
                       'from stdnum.dk.cvr import validate as v\nv(x)',
                       'import stdnum.dk.cvr\nstdnum.dk.cvr.validate(x)',
                       'import stdnum.dk.cvr\nstdnum.dk.cvr.is_valid(x)',
                       'import stdnum\nstdnum.dk.cvr.validate(x)',
                       'import stdnum.dk\nstdnum.dk.cvr.validate(x)',
                       'import stdnum.dk.cvr as v\nv.validate(x)',
                       'from stdnum.dk import cvr\ncvr.is_valid(x)',
                       'from stdnum.dk import vat\nvat.validate(x)',
                       'from stdnum.dk import vat\nvat.is_valid(x)',
                       'import stdnum.dk\nstdnum.dk.vat.validate(x)',
                       'import stdnum\nstdnum.dk.vat.validate(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('validate(x)', 'obj.validate(x)',
                       'from stdnum.dk.cvr import validate\ndef validate(x): pass\nvalidate(x)',
                       'from stdnum.dk.cvr import compact\ncompact(x)',
                       'from stdnum.dk.cvr import checksum\nchecksum(x)',
                       'stdnum.dk.personalid.validate(x)',
                       'from stdnum.dk import personalid\npersonalid.validate(x)',
                       'from stdnum.dk import personalid\npersonalid.is_valid(x)',
                       'import stdnum.dk\nstdnum.dk.personalid.validate(x)',
                       'import stdnum\nstdnum.dk.personalid.validate(x)',
                       'from stdnum.dk import cpr\ncpr.validate(x)',
                       'import stdnum.dk.cpr as v\nv.validate(x)',
                       'import stdnum.dk.cpr\nstdnum.dk.cpr.validate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum.dk import cvr, vat, personalid, cpr
            from stdnum import exceptions
        except ImportError:
            self.skipTest('stdnum unavailable')
        self.assertIs(cvr, vat)
        self.assertIs(personalid, cpr)
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('stdnum.dk.vat')
        with self.assertRaises(ModuleNotFoundError):
            importlib.import_module('stdnum.dk.personalid')
        importlib.import_module('stdnum.dk.cpr')
        good = ['13585628', 'DK 13585628', 'DK13585628', 'dk 13585628',
                'Dk 1358 5628', '1358 5628', '1358-5628', '1358.5628',
                '1358,5628', '1358/5628', '1358:5628', '12345674',
                '13585628 ', ' 13585628', '13585628\t', '13585628\n',
                '1358562\u20138', '135\u00a085628', FULLWIDTH]
        bad = ['13585627', '13585629', '00000000', '03585628', '11111111',
               '99999999', '33060700', '1358562', '135856280', '', 'DK',
               '13585628DK', 'DK13585628DK', '1358\t5628', '1358\n5628',
               '1358562\u200b8', '1358562\x008', '1358562_8', '1358562+8',
               '13585628X', '1358562a', None, 13585628, 13585628.0,
               b'13585628', 0, 1.5, True, {'a': 1}, ['13585627']]
        for v in good:
            with self.live(kind='valid', v=str(v)):
                self.assertIs(cvr.is_valid(v), True)
        for v in bad:
            with self.live(kind='invalid', v=str(v)):
                self.assertIs(cvr.is_valid(v), False)
        for v in (['13585628'], ('13585628',), {'13585628'}):
            with self.live(kind='container', v=str(v)):
                self.assertIs(cvr.is_valid(v), True)
        self.assertIs(type(cvr.is_valid('13585628')), bool)
        self.assertIs(type(cvr.is_valid('13585627')), bool)
        for v, want in (('13585628', '13585628'), ('DK 13585628', '13585628'),
                        ('DK13585628', '13585628'), ('dk 13585628', '13585628'),
                        ('Dk 1358 5628', '13585628'), ('1358 5628', '13585628'),
                        ('1358-5628', '13585628'), ('1358.5628', '13585628'),
                        ('1358,5628', '13585628'), ('1358/5628', '13585628'),
                        ('1358:5628', '13585628'), ('12345674', '12345674'),
                        ('13585628 ', '13585628'), (' 13585628', '13585628'),
                        ('13585628\t', '13585628'), ('13585628\n', '13585628'),
                        ('1358562\u20138', '13585628'), ('135\u00a085628', '13585628'),
                        (FULLWIDTH, '13585628'), ('1358562.8', '13585628'),
                        ('1358562 8', '13585628'), (['13585628'], '13585628'),
                        (('13585628',), '13585628'), ({'13585628'}, '13585628'),
                        ({'13585628': 1}, '13585628')):
            with self.live(kind='validate-return', v=str(v)):
                self.assertEqual(cvr.validate(v), want)
        for exc, values in ((exceptions.InvalidChecksum,
                             ['13585627', '13585629', '11111111', '99999999',
                              '33060700', '33060709', ['13585627']]),
                            (exceptions.InvalidFormat,
                             ['00000000', '03585628', '', 'DK', '13585628DK',
                              'DK13585628DK', '1358\t5628', '1358\n5628',
                              '1358562\u200b8', '1358562\x008', '1358562_8',
                              '1358562+8', '13585628X', '1358562a', None,
                              13585628, 13585628.0, 0, 1.5, True, b'13585628',
                              {'a': 1}, {'13585628': 1, 'x': 2}]),
                            (exceptions.InvalidLength,
                             ['1358562', '135856280'])):
            for v in values:
                with self.live(kind='exception', v=str(v)):
                    with self.assertRaises(exc) as cm:
                        cvr.validate(v)
                    self.assertIs(type(cm.exception), exc)
        for v, want in (('13585628', 0), ('12345674', 0), ('13585627', 10),
                        ('13585629', 1), ('00000000', 0), ('11111111', 8),
                        ('99999999', 6), ('3306070', 1), ('1358562', 3),
                        ('135856', 10), ('', 0), ('1', 2), ('13585628x', 0),
                        ('135856280', 0)):
            with self.live(kind='checksum', v=v):
                self.assertEqual(cvr.checksum(v), want)
        self.assertIs(type(cvr.checksum('13585628')), int)
        with self.live(kind='checksum-error', v='1358562a'):
            with self.assertRaises(ValueError) as cm:
                cvr.checksum('1358562a')
            self.assertIs(type(cm.exception), ValueError)
            self.assertFalse(isinstance(cm.exception, exceptions.ValidationError))
        for v in (None, 13585628):
            with self.live(kind='checksum-type-error', v=str(v)):
                with self.assertRaises(TypeError) as cm:
                    cvr.checksum(v)
                self.assertIs(type(cm.exception), TypeError)
        for name in ('calc_check_digit', 'calc_check_digits', 'format', 'mask',
                     'check_kps', 'to_vat', 'from_vat', 'get_region',
                     'get_birth_date', 'get_gender'):
            with self.live(kind='absent', name=name):
                self.assertFalse(hasattr(cvr, name))
        for v, want in (('13585628', '13585628'), ('DK 13585628', '13585628'),
                        ('DK13585628', '13585628'), ('dk 13585628', '13585628'),
                        ('1358 5628', '13585628'), ('1358-5628', '13585628'),
                        ('1358.5628', '13585628'), ('1358,5628', '13585628'),
                        ('1358/5628', '13585628'), ('1358:5628', '13585628'),
                        ('13585628 ', '13585628'), (' 13585628', '13585628'),
                        ('13585628\t', '13585628'), ('13585628\n', '13585628'),
                        ('1358562.8', '13585628'), ('1358562\u20138', '13585628'),
                        ('135\u00a085628', '13585628'), (FULLWIDTH, '13585628'),
                        ('', ''), ('DK', ''), ('13585628DK', '13585628DK'),
                        ('DK13585628DK', '13585628DK')):
            with self.live(kind='compact', v=str(v)):
                self.assertEqual(cvr.compact(v), want)
        with self.live(kind='vat-alias'):
            self.assertEqual(vat.validate('13585628'), '13585628')
            self.assertIs(vat.is_valid('13585628'), True)
            self.assertEqual(vat.validate('DK 13585628'), '13585628')
        with self.live(kind='personalid-alias'):
            with self.assertRaises(exceptions.InvalidLength):
                personalid.validate('13585628')
            self.assertIs(personalid.is_valid('13585628'), False)
            self.assertEqual(personalid.validate('010190-1234'), '0101901234')
        with self.live(kind='cpr-vestigial'):
            self.assertEqual(cpr.validate('211062-5629'), '2110625629')
            self.assertEqual(cpr.validate('010190-1234'), '0101901234')
            self.assertEqual(cpr.checksum('0101901234'), 7)
            self.assertEqual(cpr.validate('211062-5628'), '2110625628')
            self.assertEqual(cpr.checksum('2110625628'), 10)
            self.assertEqual(cpr.format('2110625629'), '211062-5629')
            self.assertEqual(cpr.get_birth_date('2110620629'), datetime.date(1962, 10, 21))
        inn = importlib.import_module('stdnum.ru.inn')
        with self.live(kind='inn'):
            self.assertEqual(inn.validate('1234567894'), '1234567894')
            self.assertEqual(inn.validate('123456789047'), '123456789047')
            with self.assertRaises(exceptions.InvalidLength):
                inn.validate('13585628')
            self.assertIs(inn.is_valid('13585628'), False)
            self.assertIs(inn.is_valid('00000000'), False)
            self.assertIs(inn.is_valid('0000000000'), True)
            self.assertIs(inn.is_valid('000000000000'), True)
            self.assertEqual(inn.calc_company_check_digit('123456789'), '4')
            self.assertEqual(inn.calc_personal_check_digits('1234567890'), '47')
            for name in ('calc_check_digits', 'calc_check_digit', 'format', 'mask'):
                self.assertFalse(hasattr(inn, name))
        tk = importlib.import_module('stdnum.tr.tckimlik')
        with self.live(kind='tckimlik'):
            self.assertEqual(tk.validate('17291716060'), '17291716060')
            with self.assertRaises(exceptions.InvalidChecksum):
                tk.validate('17291716050')
            self.assertIs(tk.is_valid('11111111110'), True)
            self.assertIs(tk.is_valid('00000000000'), False)
            self.assertEqual(tk.calc_check_digits('172917160'), '60')
        damm = importlib.import_module('stdnum.damm')
        verhoeff = importlib.import_module('stdnum.verhoeff')
        luhn = importlib.import_module('stdnum.luhn')
        with self.live(kind='algorithms'):
            self.assertIs(damm.is_valid('13585628'), False)
            self.assertIs(damm.is_valid('12345674'), False)
            self.assertIs(damm.is_valid('11111111'), False)
            self.assertIs(damm.is_valid('00000000'), True)
            self.assertIs(verhoeff.is_valid('13585628'), False)
            self.assertIs(verhoeff.is_valid('12345674'), False)
            self.assertIs(verhoeff.is_valid('00000000'), False)
            self.assertIs(luhn.is_valid('13585628'), False)
            self.assertIs(luhn.is_valid('12345674'), True)
            self.assertIs(luhn.is_valid('00000000'), True)
        random.seed(344)
        built = []
        dead = 0
        for _ in range(100):
            prefix = str(random.randint(1, 9)) + ''.join(random.choice('0123456789') for _ in range(6))
            total = sum(w * int(n) for w, n in zip(WEIGHTS[:7], prefix)) % 11
            digit = (11 - total) % 11
            if digit == 10:
                dead += 1
                continue
            built.append(prefix + str(digit))
        with self.live(kind='built-count'):
            self.assertEqual(len(built), 87)
            self.assertEqual(dead, 13)
        for n in built:
            with self.live(kind='built-valid', v=n):
                self.assertIs(cvr.is_valid(n), True)
        with self.live(kind='built-verhoeff'):
            self.assertEqual(sum(1 for n in built if verhoeff.is_valid(n)), 9)
        with self.live(kind='built-damm'):
            self.assertEqual(sum(1 for n in built if damm.is_valid(n)), 4)
        with self.live(kind='built-luhn'):
            self.assertEqual(sum(1 for n in built if luhn.is_valid(n)), 11)
        for last in '0123456789':
            with self.live(kind='dead-prefix', v='3306070' + last):
                with self.assertRaises(exceptions.InvalidChecksum):
                    cvr.validate('3306070' + last)

    def test_generic(self):
        for name in NAMES:
            for src in ('obj.' + name + '(x)', 'from foo import ' + name + ' as f\nf(x)'):
                with self.subTest(src=src):
                    self.assertTrue(evidence(src))
        try:
            import validators
        except ImportError:
            validators = None
        with self.subTest(live='validators-cvr'):
            if validators is None:
                self.skipTest('validators unavailable')
            for name in ('cvr', 'dk_cvr', 'danish_cvr', 'danish_vat', 'cvr_number',
                         'dk_vat', 'vat_dk'):
                self.assertFalse(hasattr(validators, name))
            self.assertEqual([a for a in dir(validators) if a.startswith(('dk_', 'danish_'))], [])
        try:
            import idutils
        except ImportError:
            idutils = None
        preds = None
        if idutils is not None:
            preds = [n for n in dir(idutils) if n.startswith('is_')]
            self.assertEqual(len(preds), 48)
        with self.subTest(live='idutils-no-cvr'):
            if idutils is None:
                self.skipTest('idutils unavailable')
            self.assertFalse(hasattr(idutils, 'is_cvr'))
            self.assertFalse(hasattr(idutils, 'is_dk_cvr'))
            self.assertEqual([a for a in dir(idutils) if 'cvr' in a.lower() or 'danish' in a.lower()], [])
        for v, want in (('13585628', (28, 18, 2)), ('13585627', (28, 18, 2)),
                        ('00000000', (28, 16, 4)), ('1358562', (28, 18, 2))):
            if idutils is None:
                self.skipTest('idutils unavailable')
            with self.live(kind='partition', v=v):
                none = false = match = 0
                for p in preds:
                    r = getattr(idutils, p)(v)
                    if r is None:
                        none += 1
                    elif r is False:
                        false += 1
                    else:
                        match += 1
                self.assertEqual((none, false, match), want)
        for v, want in (('13585628', ['pmid']), ('13585627', ['pmid']),
                        ('00000000', ['issn', 'ean8']), ('1358562', ['pmid'])):
            if idutils is None:
                self.skipTest('idutils unavailable')
            with self.live(kind='detect', v=v):
                self.assertEqual(idutils.detect_identifier_schemes(v), want)
        if idutils is None:
            self.skipTest('idutils unavailable')
        with self.live(kind='normalize-to-url'):
            self.assertEqual(idutils.normalize_pid('13585628', 'cvr'), '13585628')
            self.assertEqual(idutils.to_url('13585628', 'cvr'), '')

    def test_not_evidence(self):
        modules = ['dk.cpr', 'dk.personalid', 'no.mva', 'ua.edrpou', 'tr.tckimlik',
                   'tr.vkn', 'verhoeff', 'damm', 'luhn', 'in_.aadhaar', 'cn.uscc',
                   'au.acn', 'au.abn', 'au.tfn', 'cl.rut', 'ru.ogrn', 'hr.oib',
                   'no.fodselsnummer', 'no.kontonr', 'no.orgnr', 'isin', 'ar.dni',
                   'ee.registrikood', 'nz.ird', 'pe.cui', 'li.peid',
                   'iso7064.mod_11_10', 'iso7064.mod_11_2', 'iso7064.mod_97_10',
                   'lei', 'mt.vat', 'cr.cpf', 'eg.tn', 'gt.nit', 'isbn', 'nl.bsn',
                   'pl.regon', 'pt.nif', 'py.ruc', 'us.atin', 'us.ein', 'us.ssn',
                   'us.tin', 'co.nit', 'fi.alv', 'fi.ytunnus', 'gr.vat', 'gs1_128',
                   'hu.anum', 'lu.tva', 'me.pib', 'pt.cc', 'tw.ubn', 'ean', 'issn',
                   'pl.pesel', 'fr.siren', 'es.dni', 'isni', 'cn.ric',
                   'ru.inn', 'de.stnr', 'kr.brn', 'do.cedula']
        for mod in modules:
            for method in ('validate', 'is_valid'):
                with self.subTest(mod=mod, method=method):
                    self.assertFalse(evidence('import stdnum.' + mod + ' as m\nm.' + method + '(x)'))
        for method in ('compact', 'checksum', 'format', 'mask', 'calc_check_digit',
                       'calc_check_digits', 'check_kps', 'to_vat', 'from_vat',
                       'get_region', 'get_birth_date', 'get_gender'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.dk import cvr\ncvr.' + method + '(x)'))
        for method in ('compact', 'checksum', 'format', 'mask', 'calc_check_digit',
                       'calc_check_digits', 'get_birth_date', 'get_gender'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.dk import personalid\npersonalid.' + method + '(x)'))
        for method in ('validate', 'is_valid', 'calc_check_digit', 'calc_check_digits'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.tr import tckimlik\ntckimlik.' + method + '(x)'))
        for src in ('stdnum.dk.vat.validate(x)', 'stdnum.dk.vat.is_valid(x)',
                    'cvr.validate(x)',
                    'import re\nre.match(x,y)', 'import idutils\nidutils.is_pmid(x)',
                    'import idutils\nidutils.is_viaf(x)',
                    'import idutils\nidutils.is_ean(x)',
                    'import idutils\nidutils.is_issn(x)',
                    'import idutils\nidutils.is_gnd(x)',
                    'import idutils\nidutils.is_handle(x)',
                    'import idutils\nidutils.is_rfc3987_iri(x)',
                    'import idutils\nidutils.is_email(x)',
                    'import idutils\nidutils.is_url(x)',
                    'import idutils\nidutils.is_urn(x)',
                    'import idutils\nidutils.is_lsid(x)',
                    'import validators\nvalidators.isin(x)',
                    'import validators\nvalidators.ru_inn(x)',
                    'import stdnum.isin as x\nx.from_natid(v)',
                    'from stdnum import verhoeff\nverhoeff.checksum(x)',
                    'from stdnum import luhn\nluhn.checksum(x)',
                    'from stdnum import damm\ndamm.checksum(x)',
                    'from stdnum.iso7064 import mod_11_10\nmod_11_10.calc_check_digit(x)',
                    'from stdnum.iso7064 import mod_11_10\nmod_11_10.validate(x)',
                    'import subprocess\nsubprocess.run(["x"])',
                    '# from stdnum.dk.cvr import validate\n# validate(x)',
                    '"from stdnum.dk.cvr import validate; validate(x)"', 'if !!!'):
            with self.subTest(src=src):
                self.assertFalse(evidence(src))
        try:
            from stdnum import exceptions
        except ImportError:
            self.skipTest('stdnum unavailable')
        sweeps = (('13585628', ('ar.dni', 'cl.rut', 'ee.registrikood', 'li.peid',
                                'nz.ird', 'pe.cui', 'ua.edrpou')),
                  ('13585627', ('ar.dni', 'iso7064.mod_11_10', 'iso7064.mod_11_2',
                                'iso7064.mod_97_10', 'lei', 'li.peid', 'mt.vat', 'pe.cui')),
                  ('00000000', ('ar.dni', 'au.tfn', 'cl.rut', 'co.nit', 'damm',
                                'ean', 'fi.alv', 'fi.ytunnus', 'gr.vat', 'gs1_128',
                                'hu.anum', 'issn', 'lu.tva', 'luhn', 'me.pib',
                                'pe.cui', 'pt.cc', 'py.ruc', 'tw.ubn', 'ua.edrpou')),
                  ('1358562', ('ar.dni', 'li.peid')),
                  ('135856280', ('cr.cpf', 'eg.tn', 'gt.nit', 'isbn', 'li.peid',
                                 'nl.bsn', 'pl.regon', 'pt.nif', 'py.ruc', 'us.atin',
                                 'us.ein', 'us.ssn', 'us.tin')))
        for probe, mods in sweeps:
            for mod in mods:
                with self.live(kind='sibling-accept', mod=mod, probe=probe):
                    self.assertIs(importlib.import_module('stdnum.' + mod).is_valid(probe), True)
        aa = importlib.import_module('stdnum.in_.aadhaar')
        with self.live(kind='aadhaar'):
            self.assertEqual(aa.validate('234123412346'), '234123412346')
            with self.assertRaises(exceptions.InvalidChecksum):
                aa.validate('234123412347')
            self.assertIs(aa.is_valid('234567890195'), True)
            self.assertIs(aa.is_valid('222222222222'), False)
            self.assertIs(aa.is_valid('000000000000'), False)
            self.assertEqual(aa.format('234123412346'), '2341 2341 2346')
            self.assertEqual(aa.mask('234123412346'), 'XXXX XXXX 2346')
            self.assertFalse(hasattr(aa, 'calc_check_digit'))
        uc = importlib.import_module('stdnum.cn.uscc')
        with self.live(kind='uscc'):
            self.assertEqual(uc.validate('91350100M000100Y43'), '91350100M000100Y43')
            with self.assertRaises(exceptions.InvalidChecksum):
                uc.validate('91350100M000100Y44')
            self.assertIs(uc.is_valid('91350100M000100Y43'), True)
            self.assertIs(uc.is_valid('111111111111111111'), False)
            self.assertIs(uc.is_valid('000000000000000000'), True)
            self.assertEqual(uc.calc_check_digit('91350100M000100Y4'), '3')
            self.assertEqual(uc.format('91350100M000100Y43'), '91350100M000100Y43')
        ac = importlib.import_module('stdnum.au.acn')
        with self.live(kind='acn'):
            self.assertEqual(ac.validate('004085616'), '004085616')
            with self.assertRaises(exceptions.InvalidChecksum):
                ac.validate('999 999 999')
            self.assertIs(ac.is_valid('004085616'), True)
            self.assertIs(ac.is_valid('111111111'), False)
            self.assertEqual(ac.calc_check_digit('00408561'), '6')
            self.assertEqual(ac.format('004085616'), '004 085 616')
        ab = importlib.import_module('stdnum.au.abn')
        with self.live(kind='abn'):
            self.assertEqual(ab.validate('51824753556'), '51824753556')
            with self.assertRaises(exceptions.InvalidChecksum):
                ab.validate('00000000000')
            self.assertIs(ab.is_valid('51824753556'), True)
            self.assertIs(ab.is_valid('51824753557'), False)
            self.assertEqual(ab.calc_check_digits('824753556'), '51')
            self.assertEqual(ab.format('51824753556'), '51 824 753 556')
        tf = importlib.import_module('stdnum.au.tfn')
        with self.live(kind='tfn'):
            self.assertEqual(tf.validate('123456782'), '123456782')
            self.assertEqual(tf.validate('123 456 782'), '123456782')
            with self.assertRaises(exceptions.InvalidChecksum):
                tf.validate('123456783')
            with self.assertRaises(exceptions.InvalidChecksum):
                tf.validate('12345678')
            self.assertEqual(tf.validate('000000000'), '000000000')
            with self.assertRaises(exceptions.InvalidChecksum):
                tf.validate('111111111')
            self.assertIs(tf.is_valid('123456782'), True)
            self.assertIs(tf.is_valid('123456783'), False)
            self.assertEqual(tf.format('123456782'), '123 456 782')
        ru = importlib.import_module('stdnum.cl.rut')
        with self.live(kind='rut'):
            self.assertEqual(ru.validate('76086428-5'), '760864285')
            with self.assertRaises(exceptions.InvalidChecksum):
                ru.validate('12531909-3')
            self.assertIs(ru.is_valid('76086428-5'), True)
            self.assertIs(ru.is_valid('111111111'), True)
            self.assertEqual(ru.calc_check_digit('76086428'), '5')
            self.assertEqual(ru.format('760864285'), '76.086.428-5')
            self.assertIs(ru.is_valid('13585628'), True)
        og = importlib.import_module('stdnum.ru.ogrn')
        with self.live(kind='ogrn'):
            self.assertEqual(og.validate('1022200525819'), '1022200525819')
            self.assertEqual(og.validate('385768585948949'), '385768585948949')
            self.assertIs(og.is_valid('13585628'), False)
            self.assertIs(og.is_valid('00000000'), False)
            self.assertEqual(og.calc_check_digit('102220052581'), '10')
        oi = importlib.import_module('stdnum.hr.oib')
        with self.live(kind='oib'):
            self.assertEqual(oi.validate('33392005961'), '33392005961')
            with self.assertRaises(exceptions.InvalidChecksum):
                oi.validate('33392005962')
            self.assertIs(oi.is_valid('13585628'), False)
            self.assertIs(oi.is_valid('00000000'), False)
        fn = importlib.import_module('stdnum.no.fodselsnummer')
        with self.live(kind='fodselsnummer'):
            self.assertEqual(fn.validate('15108695088'), '15108695088')
            with self.assertRaises(exceptions.InvalidChecksum):
                fn.validate('15108695077')
            self.assertIs(fn.is_valid('13585628'), False)
            self.assertIs(fn.is_valid('00000000'), False)
            self.assertEqual(fn.calc_check_digit1('151086950'), '8')
            self.assertEqual(fn.calc_check_digit2('1510869508'), '8')
        mv = importlib.import_module('stdnum.no.mva')
        with self.live(kind='mva'):
            self.assertEqual(mv.validate('NO 995 525 828 MVA'), '995525828MVA')
            with self.assertRaises(exceptions.InvalidChecksum):
                mv.validate('NO 995 525 829 MVA')
            with self.assertRaises(exceptions.InvalidFormat):
                mv.validate('13585628')
            self.assertIs(mv.is_valid('13585628'), False)
            self.assertEqual(mv.format('995525828MVA'), 'NO 995 525 828 MVA')
        kn = importlib.import_module('stdnum.no.kontonr')
        with self.live(kind='kontonr'):
            self.assertEqual(kn.validate('15108695088'), '15108695088')
            self.assertEqual(kn.validate('01019012480'), '01019012480')
            with self.assertRaises(exceptions.InvalidLength):
                kn.validate('13585628')
            self.assertIs(kn.is_valid('13585628'), False)
        on = importlib.import_module('stdnum.no.orgnr')
        with self.live(kind='orgnr'):
            self.assertEqual(on.validate('123456785'), '123456785')
            self.assertIs(on.is_valid('13585628'), False)
        ed = importlib.import_module('stdnum.ua.edrpou')
        with self.live(kind='edrpou'):
            self.assertEqual(ed.validate('13585628'), '13585628')
            self.assertIs(ed.is_valid('13585628'), True)
        vk = importlib.import_module('stdnum.tr.vkn')
        with self.live(kind='vkn'):
            self.assertEqual(vk.validate('1234567890'), '1234567890')
            self.assertIs(vk.is_valid('13585628'), False)
            with self.assertRaises(exceptions.InvalidLength):
                vk.validate('13585628')
            self.assertTrue(hasattr(vk, 'calc_check_digit'))
        try:
            import validators
        except ImportError:
            validators = None
        if validators is None:
            self.skipTest('validators unavailable')
        with self.live(kind='validators-ru-inn'):
            self.assertIsInstance(validators.ru_inn('13585628'), validators.ValidationError)
            self.assertIs(validators.ru_inn('1234567894'), True)
        with self.live(kind='validators-isin'):
            self.assertIsInstance(validators.isin('13585628'), validators.ValidationError)
        isin = importlib.import_module('stdnum.isin')
        with self.live(kind='stdnum-isin'):
            with self.assertRaises(exceptions.InvalidLength):
                isin.validate('13585628')
        try:
            import idutils
        except ImportError:
            idutils = None
        if idutils is None:
            self.skipTest('idutils unavailable')
        for v, span in (('13585628', (0, 8)), ('12345674', (0, 8)),
                        ('1358562', (0, 7)), ('00000000', (0, 8))):
            with self.live(kind='is-pmid', v=v):
                self.assertEqual(idutils.is_pmid(v).span(), span)
        for v in ('13585628', '12345674', '1358562'):
            with self.live(kind='is-viaf', v=v):
                self.assertIs(idutils.is_viaf(v), True)
        for name in ('is_ean', 'is_ean8', 'is_issn'):
            with self.live(kind='is-ean-issn', name=name):
                self.assertIs(getattr(idutils, name)('00000000'), True)
        for v in ('13585628', '13585627', '00000000', '1358562'):
            with self.live(kind='is-gnd-none', v=v):
                self.assertIsNone(idutils.is_gnd(v))
        for name, want in (('is_handle', None), ('is_rfc3987_iri', False),
                           ('is_email', None), ('is_url', False),
                           ('is_urn', False), ('is_lsid', False),
                           ('is_rfc3987_ipath_absolute', False)):
            with self.live(kind='is-other', name=name):
                self.assertIs(getattr(idutils, name)('13585628'), want)

    def test_cli(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as ex:
                main(['--version'])
        self.assertEqual(ex.exception.code, 0)
        self.assertEqual(output.getvalue().strip(), '0.1.0')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'README.md').write_text('validate cvr')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            payload = json.loads(out.getvalue())
            self.assertEqual(set(payload), {'findings', 'production_evidence', 'test_evidence',
                                            'documents', 'source_files'})
            self.assertEqual(set(payload['findings'][0]), {'id', 'severity', 'message'})
            self.assertEqual(payload['findings'][0]['id'], 'documented-cvr-validation-claim-false')
            self.assertEqual(payload['findings'][0]['severity'], 'HIGH')
            self.assertIs(payload['production_evidence'], False)
            self.assertIs(payload['test_evidence'], False)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 2)
            self.assertIn('Documents: 1; Python files: 0', out.getvalue())
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    main(['audit', tmp, '--fail-on', 'MEDIUM'])
            self.assertEqual(ex.exception.code, 1)
            (root / 'README.md').write_text('no cvr validation')
            (root / 'x.py').write_text('from stdnum.dk import cvr\ncvr.validate(x)')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],
                             'documented-no-cvr-validation-claim-false')
            (root / 'README.md').unlink()
            (root / 'x.py').unlink()
            (root / 'docs').mkdir()
            (root / 'docs/a.md').write_text('validate cvr')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--ignore', 'docs', '--ignore', 'unused']), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp]), 2)
            (root / 'docs/a.md').unlink()
            (root / 'tests').mkdir()
            (root / 'tests/test_impl.py').write_text('from stdnum.dk import cvr\ncvr.validate(x)')
            (root / 'docs/a.md').write_text('validate cvr')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],
                             'documented-cvr-validation-claim-false')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp]), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--fail-on', 'medium']), 2)
            (root / 'tests/test_impl.py').unlink()
            (root / 'docs/a.md').unlink()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp])
            self.assertEqual((rc, out.getvalue().strip()), (0, 'PASS'))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 0)
            self.assertIn('PASS', out.getvalue())
            self.assertIn('Documents: 0; Python files: 0', out.getvalue())
        with self.assertRaises(OSError):
            audit('/nonexistent-r344-path')
        with self.assertRaises(OSError):
            audit(Path(__file__).resolve().parents[1] / 'README.md')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(['audit', '/nonexistent-r344-path']), 1)
        self.assertEqual(audit(Path(__file__).resolve().parents[1])['findings'], [])
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(readme.splitlines()[0], '# Danish company number claim audit')
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('the phrase', readme)
        self.assertNotIn('a tool that', readme)
        self.assertNotIn('documented-cvr-validation-claim-false', prose(readme))
        self.assertNotIn('dk-cvr-validation-claim-audit', prose(readme))
        for phrase in PHRASE_HAZARDS:
            with self.subTest(phrase=phrase):
                block = '```\n' + phrase + '\n```'
                self.assertIn(block, readme)
                tail = readme.split(block, 1)[1]
                self.assertIn('The bare wording above', tail.split('```', 1)[0])


if __name__ == '__main__':
    unittest.main()
