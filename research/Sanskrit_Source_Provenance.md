# Digital source provenance

Original Sanskrit root witnesses used for complete research-range extraction. Source snapshots are not bundled; the public URLs support independent inspection. Snapshot checksums record the accessed witness, not a timeless identity of the underlying text. Files can change on their hosts. HTML extraction preserves source labels; the generated CSV includes root Sanskrit only.

| Snapshot | Source URL | HTML SHA-256 |
|---|---|---|
| mb.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm) | f3939255b4c646e06da1d68622903ac4e9b10b4a3bee07136ef2228c4f63ca84 |
| virata.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/1_sanskr/2_epic/mbh/mbh_04_u.htm) | e56d86118e43ba5a4fd0699287547a6037a7bbe9bfa296c05e385dbd8c526da3 |
| hv.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/1_sanskr/2_epic/mbh/ext/hv_conpu.htm) | b791af868d832386b57d2a50cd27eb816798504e9b4961b1cad3b16e86e723eb |
| bp.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAgavatapurANa.htm) | fdd917f15207e64e3396a7d76bf8f5ea690260d3ef9c5719e0a8c03760d3da28 |
| vp.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_viSNupurANa-crit.htm) | 7743d1870dc5531c156a0ee700a0556d6bc3b0253ce9ac549a51641ce6f86c8b |
| ss.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/1_sanskr/6_sastra/8_jyot/surysidu.htm) | 88fbd81850581577026f8bc314273f82fddd1dc2c3f7b2889c06405e77ea3953 |
| rv.html | [Source](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_lagadha-RgvedavedAGgajyotiSa.htm) | 8c22ba8744c54eebfa5d669d137b6328b415c1ea169094598a4ea6eedab0d57f |
| brahma.html | [Source](https://library.livingbliss.org/puranas/brahma/181) | 5184ea44f2e1d36f7fa4f8d43875efc53d2dc98c098d02c6a6ec05e87cdd9fbf |
| b182.html | [Source](https://library.livingbliss.org/puranas/brahma/182) | 2f64c2216530a43d60cc975343e597e76da74693636a1c9bbabae156294356f2 |
| agni.html | [Source](https://library.livingbliss.org/puranas/agni/183) | 5dfba8f6576d488949421309256408c4425154622f3744049f6d0fcd3d8e8b02 |
| a12.html | [Source](https://library.livingbliss.org/puranas/agni/12) | eedc5542deb3d9571678b4c809bb905fae67b35b7811f920a3a8975d1469217f |
| garga10.html | [Source](https://book.yugala.org/garga-samhita/1/10) | ec81eedffa6639f198244026774ab361d26d44807a6fe44a8671ca45abeec4b9 |
| garga11.html | [Source](https://book.yugala.org/garga-samhita/1/11) | 4577ccf5342cb9411bf4d8d9ce72a3ef5aa20ea2efcb2ae6663d2cc6534cd51d |
| garga45.html | [Source](https://book.yugala.org/garga-samhita/4/5) | fadf4cfe78ff9acd0d4270f64a5b0ff4aa628c4fbae48b3f38865a0d249ef75d |
| yajus.html | [Source](https://indike.org/pramana/in.vedanga.jyotisa.yajus) | baadd36e58c553f71b63961e2688771f5a547e3ebdfc18b3cf4bd12c04b0fdec |
| matsya271.html | [Source](https://book.yugala.org/matsya-purana/1/271) | 421791c4c91fbd01830ce5ae1d6331bf453f5ed85975b063a8f2ab52fc3817fa |

For a reproducible local extraction, save the HTML witness files with the names above. For the line-oriented source extracts `mb, virata, hv, bp, vp, ss, rv, brahma, b182, agni, a12`, preserve source line breaks in `.txt` files. Run `python scripts/expand_sanskrit_corpus.py PATH_TO_SNAPSHOTS` with lxml installed. The line-oriented files can vary with HTML text extraction; compare the original source IDs and the committed ledger. The source selection does not change the engine.
