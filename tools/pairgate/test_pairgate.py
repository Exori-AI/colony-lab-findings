#!/usr/bin/env python3
"""python3 test_pairgate.py"""
import contextlib, io, pathlib, random, tempfile, unittest
import pairgate as p

HEAD = 'id,type,t1,t2,p1,p2\n'
def row(i, sec, gap=1, typ='win', h=10):
    return f'{i},{typ},2026-12-31T{h:02d}:00:00Z,2026-12-31T{h:02d}:{int(sec) // 60:02d}:{int(sec) % 60:02d}Z,100,{100 + gap}\n'
def run(text, *args):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d, 'a.csv'); f.write_text(text); b = io.StringIO()
        with contextlib.redirect_stdout(b): c = p.main([str(f), '--window', '45-90', *args])
    return c, b.getvalue()

class T(unittest.TestCase):
    def test_edges_are_inside(self):
        for s, ok in ((44, 0), (45, 1), (90, 1), (91, 0)):
            self.assertIn(f'{ok} inside', run(HEAD + row(1, s), '--times-only')[1], s)
    def test_prices_cannot_change_who_is_in(self):
        rows = [(i, random.Random(i).choice((30, 60, 200))) for i in range(60)]
        a = run(HEAD + ''.join(row(i, s, 0) for i, s in rows), '--times-only')
        b = run(HEAD + ''.join(row(i, s, 9999) for i, s in rows), '--times-only')
        self.assertEqual(a, b)
    def test_decide_refuses_a_row_with_a_price(self):
        with self.assertRaises(AssertionError): p.decide({'t1': '', 't2': '', 'p1': '1'}, 45, 90)
    def test_backwards_has_its_own_reason(self):
        self.assertIn('1 second read is before the first', run(HEAD + 'x,win,2026-12-31T10:01:00Z,2026-12-31T10:00:00Z,1,2\n')[1])
    def test_times_only_says_nothing_about_prices(self):
        c, out = run(HEAD + ''.join(row(i, 60) for i in range(100)), '--times-only'); self.assertEqual(c, 0); self.assertNotIn('win', out)
    def test_too_few_is_not_clean(self):
        c, out = run(HEAD + ''.join(row(i, 60) for i in range(99))); self.assertEqual(c, 3); self.assertIn('no band yet, n = 99 of 100', out)
    def test_hundred_gives_the_90th(self):
        c, out = run(HEAD + ''.join(row(i, 60, i + 1) for i in range(100))); self.assertEqual(c, 0); self.assertIn('at most 90 (n = 100', out)
    def test_one_short_type_keeps_exit_3(self):
        c, out = run(HEAD + ''.join(row(i, 60) for i in range(100)) + row('x', 60, typ='place')); self.assertEqual(c, 3); self.assertIn('place: no band yet, n = 1', out)
    def test_a_rejected_pair_does_not_count(self):
        self.assertEqual(run(HEAD + ''.join(row(i, 60) for i in range(99)) + row('x', 300))[0], 3)
    def test_unreadable_price_is_2(self):
        for bad in ('', 'n/a', 'nan', 'inf'):
            t = HEAD + ''.join(row(i, 60) for i in range(100)) + f'x,win,2026-12-31T10:00:00Z,2026-12-31T10:01:00Z,100,{bad}\n'
            c, out = run(t); self.assertEqual(c, 2, bad); self.assertNotIn('90% of', out)
    def test_a_missing_time_is_rejected_and_counted(self):
        self.assertIn('1 a time is missing', run(HEAD + row(1, 60) + 'x,win,2026-12-31T10:00:00Z,,1,2\n')[1])
    def test_a_time_it_cannot_read_stops_it(self):
        for a, b in (('yesterday', 'now'), ('2026-12-31T10:00:00Z', '2026-12-31T10:01:00'), ('31/12/2026 10:00', ''), ('', 'soon')):
            c, out = run(HEAD + row(1, 60) + f'x,win,{a},{b},1,2\n'); self.assertEqual(c, 2, a); self.assertIn('the times of x', out)
    def test_it_says_how_spread_the_pairs_are(self):
        self.assertIn('1 day and 1 separate hour. Under 20 days, so', run(HEAD + ''.join(f'{i},win,2026-12-31T10:{i:02}:00Z,2026-12-31T10:{i + 1:02}:00Z,1,2\n' for i in range(50)), '--min', '50')[1])
        self.assertIn('2 days and 3 separate hours\n', run(HEAD + 'a,win,2026-12-30T10:00:00Z,2026-12-30T10:01:00Z,1,2\nb,win,2026-12-31T10:00:00Z,2026-12-31T10:01:00Z,1,2\nc,win,2026-12-31T11:00:00Z,2026-12-31T11:01:00Z,1,2\n', '--min', '3')[1])
    def test_twenty_days_get_no_warning(self):
        at = lambda d: ''.join(f'{i},win,2026-12-{1 + i % d:02}T10:{i // d:02}:00Z,2026-12-{1 + i % d:02}T10:{i // d + 1:02}:00Z,1,2\n' for i in range(100))
        c, out = run(HEAD + at(20)); self.assertEqual(c, 0); self.assertIn('20 days and 20 separate hours\n', out)
        self.assertIn('19 separate hours. Under 20 days', run(HEAD + at(19))[1])
        self.assertNotIn('Under 20', run(HEAD + at(3), '--min', '101')[1])
    def test_one_whole_day_is_still_one_day(self):
        t = ''.join(f'{i},win,2026-12-30T{i % 24:02}:{i // 24:02}:00Z,2026-12-30T{i % 24:02}:{i // 24 + 1:02}:00Z,1,2\n' for i in range(100))
        self.assertIn('1 day and 24 separate hours. Under 20 days', run(HEAD + t)[1])
    def test_a_space_does_not_make_a_new_type(self):
        self.assertIn('n = 2 of 100', run(HEAD + row(1, 60) + row(2, 60, typ='win '))[1])
    def test_one_instant_written_two_ways(self):
        t = HEAD.strip() + ',u1,u2\n' + row(1, 60).strip() + ',2026-12-31T10:00:00Z,2026-12-31T11:00:00+01:00\n'
        self.assertIn('1 of the 1 kept pairs show the same', run(t)[1])
    def test_a_space_does_not_make_a_new_id(self):
        self.assertIn('id used more than once: 1', run(HEAD + row(1, 60) + row('1 ', 60))[1])
    def test_reject_needs_the_columns(self):
        c, out = run(HEAD + ''.join(row(i, 60) for i in range(100)), '--same-page', 'reject'); self.assertEqual(c, 2); self.assertIn('needs the columns', out)
    def test_blank_last_updated_is_said(self):
        t = HEAD.strip() + ',u1,u2\n' + row(1, 60).strip() + ',a,\n' + row(2, 60).strip() + ',a,b\n'
        self.assertIn('1 of them lack', run(t)[1])
    def test_settings_that_make_no_sense(self):
        f = HEAD + row(1, 60)
        for a in (('--min', '0'), ('--window', '90-45'), ('--window', '45'), ('--window', '45-inf'), ('--window', 'nan-nan')):
            c, out = run(f, *a); self.assertEqual(c, 2, a); self.assertIn(a[0], out)
    def test_it_says_which_reason(self):
        self.assertIn('only one has a time zone', run(HEAD + 'x,win,2026-12-31T10:00:00Z,2026-12-31T10:01:00,1,2\n')[1])
        self.assertIn("£5.50", run(HEAD + 'x,win,2026-12-31T10:00:00Z,2026-12-31T10:01:00Z,1,£5.50\n')[1])
    def test_a_row_without_an_id(self): self.assertIn('a row has no id', run(HEAD + row('', 60))[1])
    def test_cannot_tell(self):
        for t in ('', HEAD, 'id,type,t1,t2,p1\n1,a,b,c,d\n', HEAD + row(1, 60) * 2, HEAD + '1,win,2026-12-31T10:00:00Z\n'):
            c, out = run(t); self.assertEqual(c, 2, t); self.assertIn("CAN'T TELL", out)
    def test_same_page(self):
        h = HEAD.strip() + ',u1,u2\n'; t = h + row(1, 60).strip() + ',a,a\n' + row(2, 60).strip() + ',a,b\n' + row(3, 60).strip() + ',,\n'
        self.assertIn('1 of the 3 kept pairs show the same', run(t)[1])
        self.assertIn('1 same page twice', run(t, '--same-page', 'reject')[1])
        self.assertIn("can't tell whether a pair is one cached page", run(HEAD + row(1, 60))[1])
    def test_range_covers_about_nine_in_ten(self):
        r = random.Random(1); hit = 0
        for _ in range(2000):
            a = p.band_range([r.random() for _ in range(100)]); hit += a[0] <= .9 <= a[1]
        self.assertGreater(hit / 2000, .89)
    def test_range_needs_enough(self): self.assertIsNone(p.band_range([1, 2, 3]))

unittest.main()
