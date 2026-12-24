# Guess, written before the run

15 archives of art, poems, music, television and nature. Three questions each, with the checker from [nonsense-search](../nonsense-search/): a real word, `zzzzqqqxx`, and the two together (`museums.py`).

What I had seen first: I asked 25 addresses the real word only, to find out which ones answer. These 15 did. In that answer the Art Institute of Chicago said "penguin" matched 133,668 works, which looks like its whole collection. So number 2 is partly known to me and isn't a clean guess.

1. Judged (not CAN'T TELL): 10 to 14 of 15, point 12.
2. Chicago is FINDS NONSENSE.
3. FINDS NONSENSE, Chicago included: 1 to 3, point 2.
4. DROPS A WORD: 3 to 7, point 5. The general APIs gave 5 of 23. Searches made for looking around should be looser.
5. poetrydb and marine species are the likeliest CAN'T TELL, because they may answer an empty search with an error.

Limit: I picked the archives and the words. One nonsense word, one real word each.

# Guess for the second question: does the made-up word matter?

`museums.txt` has the answers to the questions above. Wellcome found 190 works for `zzzzqqqxx` and 0 for `vvvkkkjjq`, which I tried by hand afterwards. So one nonsense word can accuse a search that is fine, or clear one that isn't. `words.py` asks six made-up words, each alone, on these 15 and on the searches in nonsense-search. Three of the six can be pronounced.

Known before: the `zzzzqqqxx` column (from `museums.txt` and nonsense-search), and `vvvkkkjjq` for Chicago and Wellcome.

6. Of the searches that gave 0 for `zzzzqqqxx`, 2 to 7 find something for at least one of the other five words, point 4.
7. The three words that can be pronounced find something more often than the three that can't (Chicago left out).
8. Chicago finds something for all six.
