# Week 1

## What I did
- Explored Udir's Grep API by hand and documented its structure.
- Wrote a fetcher that saves the raw files and can resume after a crash.
- Filtered the maths curriculum to ungdomsskole (grades 8 to 10).
- Copied the raw files and a manifest to a Databricks volume.

## File count
- Grep: 111 files (1 læreplan, 9 kompetansemålsett, 101 kompetansemål)
- Ungdomsskole: 32 kompetansemål (10, 11 and 11 for grades 8, 9 and 10)

## What went wrong, and the fix
- The default text is Nynorsk. I ask for Bokmål first and fall back to the default.
- MAT01-06 covers the whole grunnskole. I keep the raw data and filter it afterwards.
- CI failed on import formatting. Now I run ruff and pytest before every push.

## Not done yet
- Lovdata, udir.no and regjeringen.no. Grep has to work from start to finish first.
