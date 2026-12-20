# Can Prajāpati’s kalās date a geological cycle?

Use Python 3 in the extracted directory. Run python check.py for the numerical scenarios. The calculation starts with the year’s ritual count, eight offerings in each group (Śatapatha Brāhmaṇa 10.4.1.16), and separately with the Purāṇic and astronomical rules. No geological data enter it. The only input to the time conversions beyond the traditional spans is the hypothesis that each indicated span can be divided into as many equal intervals as there are ritual parts.

## What the passages establish

- Śatapatha Brāhmaṇa 10.4.1.16–19 associates two groups with halves of the year and an intervening act with the seventeenth. The bodily parallel counts syllables and identifies a unifying breath. No duration for the intervening act is supplied.
- Bṛhadāraṇyaka 1.5.14–15 distinguishes fifteen varying parts from a persistent sixteenth. Śaṅkara reads the varying parts in lunar time. The analogy with wealth and its possessor shows why a part can have a distinct function.
- Praśna 1.9, 12–13 repeats the paired pattern at different scales. Question 6 has a different list of sixteen. Śāṅkhāyana Āraṇyaka 7.21 places kalās among units of time. Neither specifies a sixteenth of a Kalpa.
- Sūrya Siddhānta 14.21 distinguishes the Manvantara and Kalpa measures. Chapter 1 supplies the quantitative rules. Manu 1.67 and 1.72 distinguish the scale of the gods from that of Brahmā.
- The eight kalās in Wilson’s note 6 to Viṣṇu Purāṇa 1.3 appear within a remainder expressed using many units. The corresponding wording is in additional material at 1.3.20*22 in the GRETIL critical text. It does not prescribe eight major periods.
- Jaiminīya Brāhmaṇa 1.28 concerns offerings. Neuter brahma in that passage cannot by itself be translated as Brahmā’s daytime.

## Arithmetic and limits

Each age cycle lasts 4.32 million years. Four tenths of that give one junction. The Kalpa contains 14 reigns of 71 cycles and 15 junctions. Dividing the whole daytime by the ritual count gives 270 million years. Removing the middle junction first gives 269.892. Dividing a day with its night gives 540. These are alternatives for testing the missing assignment. None is an observed recurrence. The difference between a half Kalpa and seven start-to-start intervals is half a junction.

## Reproduction and coverage

references.tsv supplies passage links. inventory.csv records the source hashes and search counts from 44 selected digital files, including excerpts and overlapping works. This is a sample. It omits some books, including Śatapatha book 12, and many recensions. The interpretive source reading also uses material outside this screen.

Optionally run python check.py fetch with curl and internet access in a working copy. It downloads the sources in urls.txt and regenerates inventory.csv and candidates.csv. The first line of arithmetic.txt records the number of files, loose matches and tighter matches from the run with texts present. A run without texts prints only the arithmetic. Search offsets are normalized character positions. The filter looks for variants of sixteen within 350 characters of selected cosmic terms and flags those also within 120 characters of possible kalā forms. Normalization can conflate letters. Sandhi, OCR, alternate expressions and distant passages can evade the filter. The two tighter matches are comparisons of merit involving a sixteenth, not chronological rules. Importantly, the main eight-plus-eight passage comes from reading beyond the filter. No absence claim for the entire literature follows from these counts.
