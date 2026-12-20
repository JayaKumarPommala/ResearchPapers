# Research paper: Kakudmī and the 233.28-Million-Year Galactic Cycle

**[Read the complete research paper — Sanskrit verses, inline figures, calculations and appendices](Kakudmi_233_28_Myr_Paper.md)**

[Supporting research files and datasets](Research/08_Kakudmi_233_28_Myr_Paper/README.md)

---

# Kakudmī, the kalpa and the moving sky

An offline fieldbook on Sanskrit astronomy, traditional time cycles and the motion of the celestial pole. The 18 chapters pair source passages with mathematical derivations, interactive models and runnable Python examples.

## Read the fieldbook

1. Choose **Code → Download ZIP** on GitHub, then extract the entire archive. You can also clone the repository.
2. Open **START_HERE.html** in a browser. Keep the folders together so the local links, fonts and models work.
3. Choose **Interactive sphere** to explore the celestial sphere, cosmic shells, Ākāśagaṅgā and the moving pole atlas. Chapter 11 also includes the sphere.

The HTML works offline without a server. GitHub's file viewer shows the source code of the HTML pages.

## Latest findings on Bhakakṣā and the Galactic year

[Bhakakṣā and the sixty solar years](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md) brings together the Sanskrit passages, worked calculations and four [Python checks](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#code) that run independently with the standard library.

| Question | Finding |
| --- | --- |
| [What does 60 measure?](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#sixty) | The Sūrya Siddhānta assigns the stellar circuit 60 solar circumferences. Equal linear travel explains the equivalent 60 years of planetary travel. The historical reason for choosing 60 remains open. |
| [Does the scale fit the Milky Way?](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#lakh) | Setting the solar radius to 1 AU gives an outer radius of 68,310 light-years but places the stars at only 60 AU. The same scale cannot fit both distances. |
| [Why 100,000 years?](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#clock) | Dividing Brahmā’s day and night into 86,400 seconds gives 100,000 Earth years per scaled second. Light travels 100,000 light-years in that many Julian years by definition. |
| [Are there 19 Galactic turns per kalpa?](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#ratio19) | Exactly 19 implies 227.37 million years per turn. The 233.28-million-year proposal gives 18.52 turns and assumes Kakudmī’s 27 mahāyugas span 180°. |
| [Does the orbit match both angles?](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#shared) | In the adopted Cepheid rotation model, the best shared starting phase still misses the 180° and 360° targets by about 5.61° each. The exact period remains unconfirmed. |

The [Dhruva and Śiśumāra study](Research/05_Galactic_Orbit/Bhakaksha-60-Solar-Years.md#dhruva) maps 14 nakṣatras on each side of the figure and distinguishes the sky’s apparent daily rotation from the physical motion of individual stars.

## Explore the evidence

| Start with | What it contains |
| --- | --- |
| [Sanskrit readings](Sanskrit_Readings.md) | 90 selections with Devanagari, IAST, English renderings, word meanings and reading notes |
| [Commentaries](Book/commentaries.html) | 13 selected traditional explanations, including short Sanskrit excerpts and English summaries |
| [Formula index](Book/formulas.html) | 77 formulas with derivations and worked examples |
| [Passage map](Passage_Map.csv) | Connections between the readings and the calculations |
| [Research index](Research/00_Original_Index/Kakudmi_and_Kalpa_Research_Index.md) | Findings, assumptions, open questions and further studies |

The fieldbook distinguishes textual statements from interpretations and testable models. For example, Bhāgavata Purāṇa 9.3.32 gives the elapsed time as 27 four-age cycles. Treating that interval as half a Galactic revolution is a research hypothesis. The moving sky illustrations use compressed time scales.

## Run the calculations

The chapter examples use only the Python standard library. From the repository root, use Python 3.12 to list the chapters, run one example or check all 18.

```sh
python -X utf8 Run_Examples.py --list
python -X utf8 Run_Examples.py 7
python -X utf8 Run_Examples.py all
```

For the larger studies, read the instructions in the relevant [research folder](Research/) before running its scripts. Some use data files, additional packages, native libraries or network services. [requirements.txt](requirements.txt) records the Python dependencies used for those studies.

## Check the files

[File_Inventory.csv](File_Inventory.csv) records the origin and treatment of the fieldbook files. [Verification.csv](Verification.csv) records the original checks. On a system with GNU coreutils, run `sha256sum -c SHA256SUMS.txt` from the root to verify the original fieldbook payload. The original manifest excludes itself, the repository README, Git configuration files and later additions such as the Bhakakṣā note.

## Credits

See the [Noto font license](Book/Noto-License.txt) and the [HYG star catalogue documentation](Research/06_Dhruva_and_Shishumara/Dhruva-Calculations/HYG-README.md). HYG catalogue data and derivatives retain their CC BY-SA 4.0 terms. Source studies preserve their own attribution and data notes.
