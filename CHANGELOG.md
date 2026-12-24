# Changelog

## [0.19.1](https://github.com/cedricziel/folio/compare/v0.19.0...v0.19.1) (2026-12-24)


### Bug Fixes

* **auth:** show a confirmation page for direct logout visits ([07da8b8](https://github.com/cedricziel/folio/commit/07da8b8b6c7c381ecb969327917ce42ed6a2e077))
* **auth:** show a confirmation page for direct logout visits ([#668](https://github.com/cedricziel/folio/issues/668)) ([54e3f9a](https://github.com/cedricziel/folio/commit/54e3f9a8003d8bed43839f31cdc76699d8a11fdb))

## [0.19.0](https://github.com/cedricziel/folio/compare/v0.18.1...v0.19.0) (2026-11-30)


### ⚠ BREAKING CHANGES

* **apple:** require SDK and OS 27.2 ([#605](https://github.com/cedricziel/folio/issues/605))
* **apple:** Apple apps and extensions now require iOS 27.2 or macOS 27.2. FolioKit requires Swift tools 6.4.

### Features

* **api:** add conditional file replacement and revision restore ([#558](https://github.com/cedricziel/folio/issues/558)) ([6fe65c6](https://github.com/cedricziel/folio/commit/6fe65c672d3a01d03a475be30be519366a3c96aa))
* **api:** publish conditional document file revisions ([afc030e](https://github.com/cedricziel/folio/commit/afc030ec031bca9c3b3a34c9e4d070efcfa676c9))
* **apple:** browse and save document file revisions ([#596](https://github.com/cedricziel/folio/issues/596)) ([6bbfe0b](https://github.com/cedricziel/folio/commit/6bbfe0be5508f64aa540618dfcfdd3219cb15090))
* **apple:** choose typed custom field workflow conditions ([#556](https://github.com/cedricziel/folio/issues/556)) ([54e012a](https://github.com/cedricziel/folio/commit/54e012a915acdcc1af2dd5fa550dac9040854e90))
* **apple:** edit captured ingestion workflow conditions ([2f7e9fa](https://github.com/cedricziel/folio/commit/2f7e9fa893f61fdfdce04e8ec19f8e96a3e54ada))
* **apple:** edit grouped document change conditions ([3e0c94d](https://github.com/cedricziel/folio/commit/3e0c94d5607e61319de79ca3e755ef2e574a53a8))
* **apple:** edit grouped document change conditions ([#628](https://github.com/cedricziel/folio/issues/628)) ([483b50f](https://github.com/cedricziel/folio/commit/483b50f30b80f32b1b241f33c7e48375f25095d3))
* **apple:** edit ingestion workflow conditions ([#623](https://github.com/cedricziel/folio/issues/623)) ([cebf798](https://github.com/cedricziel/folio/commit/cebf798f6e3653ac754d4712e69aeaa14c52cdf1))
* **apple:** preview recognized text during scan review ([836269d](https://github.com/cedricziel/folio/commit/836269df117253ff871e5354c6609bb3c1877c39))
* **apple:** preview recognized text during scan review ([#607](https://github.com/cedricziel/folio/issues/607)) ([16b6331](https://github.com/cedricziel/folio/commit/16b6331df3ae9542631cb0a077fa92323a033b8b)), closes [#202](https://github.com/cedricziel/folio/issues/202)
* **apple:** publish files from document revision history ([73a27b8](https://github.com/cedricziel/folio/commit/73a27b896377dd25179de282ef264a1c8a22c0bb))
* **apple:** publish PDF ink markup as file revisions ([617bb21](https://github.com/cedricziel/folio/commit/617bb2183fab2ac503a661bc0a248ce2486317bd))
* **apple:** publish PDF ink markup as file revisions ([#636](https://github.com/cedricziel/folio/issues/636)) ([2745f87](https://github.com/cedricziel/folio/commit/2745f87f09141059cdeac61381f32331da8114a0))
* **apple:** replace and restore files from revision history ([#624](https://github.com/cedricziel/folio/issues/624)) ([3857072](https://github.com/cedricziel/folio/commit/3857072ee1df08bf020a0a970f5c3f956d162e97))
* **apple:** select workflow triggers from the catalog ([#572](https://github.com/cedricziel/folio/issues/572)) ([6256982](https://github.com/cedricziel/folio/commit/62569822227126bda05c47a14f191f331075aac5))
* **apple:** show read-only workflows to vault members ([0f4dcb9](https://github.com/cedricziel/folio/commit/0f4dcb928d3cbb7e4abd6c18151ae08943938ee9))
* **file-provider:** search authorized vaults from Finder ([b7db915](https://github.com/cedricziel/folio/commit/b7db91536aa74ea4f0faf1b88799b928e0bb4967))
* **file-provider:** search authorized vaults from Finder ([#609](https://github.com/cedricziel/folio/issues/609)) ([ebe5713](https://github.com/cedricziel/folio/commit/ebe571386309f8105f7d559ee3946535a357163b)), closes [#365](https://github.com/cedricziel/folio/issues/365)
* **mcp:** expose file history and revision originals ([#597](https://github.com/cedricziel/folio/issues/597)) ([0777843](https://github.com/cedricziel/folio/commit/0777843af15892f2f8349ce4027f83d40ab73b02))
* **revisions:** enable verified file publication and processing ([89b4ca4](https://github.com/cedricziel/folio/commit/89b4ca484b4d08a8e95a36c3bb6e6f62f2ce96b1))
* **revisions:** enable verified file publication and processing ([#625](https://github.com/cedricziel/folio/issues/625)) ([ca025c8](https://github.com/cedricziel/folio/commit/ca025c8b928de82bb6030b63cd46371a9febf22b))
* **saved-views:** restore exact custom field filters ([#581](https://github.com/cedricziel/folio/issues/581)) ([6987e86](https://github.com/cedricziel/folio/commit/6987e86bbb2f4b0c23ffe95891ce21b3ce6cd865))
* **web:** replace and restore files from revision history ([67764fd](https://github.com/cedricziel/folio/commit/67764fd7983a3b37275bfd9228a9a251eeb55e03))
* **web:** replace and restore files from revision history ([#618](https://github.com/cedricziel/folio/issues/618)) ([239ffea](https://github.com/cedricziel/folio/commit/239ffeae9041eae82534ea14122f0e3bdd99e32f))
* **workflows:** add date review and revision conditions ([#577](https://github.com/cedricziel/folio/issues/577)) ([c9ecc52](https://github.com/cedricziel/folio/commit/c9ecc52f22dbdd6786d33bcfc3385b6b28fcd5f5))
* **workflows:** author processing filters on the web ([#598](https://github.com/cedricziel/folio/issues/598)) ([0398b30](https://github.com/cedricziel/folio/commit/0398b30b527f9ae13163c8b4ff718ab2bd3e0fde))
* **workflows:** author typed custom-field actions ([#621](https://github.com/cedricziel/folio/issues/621)) ([22752bf](https://github.com/cedricziel/folio/commit/22752bf6ae1633ceb8dfd3e235e22d3ce9b3a4fd))
* **workflows:** build ordered workflows on web and Apple ([d8748ad](https://github.com/cedricziel/folio/commit/d8748ad6631d8a6fbe4d75d09f32a7a5518f606b))
* **workflows:** build ordered workflows on web and Apple ([#620](https://github.com/cedricziel/folio/issues/620)) ([71de25d](https://github.com/cedricziel/folio/commit/71de25d5551968ce27c1976c3e054be6618a5d45))
* **workflows:** commit ordered document actions atomically ([#579](https://github.com/cedricziel/folio/issues/579)) ([8d843e7](https://github.com/cedricziel/folio/commit/8d843e74050362fbf4437ea38a95b124bae8a9a0))
* **workflows:** compose typed custom-field actions ([0a5de7c](https://github.com/cedricziel/folio/commit/0a5de7ca5e9d77adf38a74078a8133547f37295f))
* **workflows:** consume scoped foundation and workflow events ([23aea6f](https://github.com/cedricziel/folio/commit/23aea6f5fa577945c0425086f4ec2d7be647e1f9))
* **workflows:** consume scoped foundation and workflow events ([#633](https://github.com/cedricziel/folio/issues/633)) ([9dccac3](https://github.com/cedricziel/folio/commit/9dccac30e4bedc584bd7707c34ecbb39cda9637d))
* **workflows:** dispatch shared saved-view events ([343b663](https://github.com/cedricziel/folio/commit/343b6637a75c0104915774b861e7f650d7c6ac44))
* **workflows:** dispatch shared saved-view events ([#615](https://github.com/cedricziel/folio/issues/615)) ([b519505](https://github.com/cedricziel/folio/commit/b5195050ef53d853e8f20a9e4e47b544f0fad77a))
* **workflows:** edit document predicates with revision checks ([502077d](https://github.com/cedricziel/folio/commit/502077d326a702ea1d4b291bf1711d28c584098a))
* **workflows:** edit document predicates with revision checks ([#626](https://github.com/cedricziel/folio/issues/626)) ([87d7538](https://github.com/cedricziel/folio/commit/87d75383ae445dc8d24b5ff5405c15309124dd48))
* **workflows:** enqueue durable UTC schedules ([#578](https://github.com/cedricziel/folio/issues/578)) ([6d7e40c](https://github.com/cedricziel/folio/commit/6d7e40c4f02fcb3ab1b7a113229efb7f0c27aee3))
* **workflows:** filter date, review and file revision events ([1a39030](https://github.com/cedricziel/folio/commit/1a39030d6b899464862695c25513f571483f11d0))
* **workflows:** match committed document metadata changes ([71bd997](https://github.com/cedricziel/folio/commit/71bd997be03c591546a96038a9ed0b9414efb214))
* **workflows:** match committed document metadata changes ([#589](https://github.com/cedricziel/folio/issues/589)) ([ed28786](https://github.com/cedricziel/folio/commit/ed2878686e09afd4652360fba365581801e33eb9))
* **workflows:** schedule runs relative to document dates ([34bc60c](https://github.com/cedricziel/folio/commit/34bc60c6d10931c8346e46c3e0e8c8846a014247))
* **workflows:** schedule runs relative to document dates ([#634](https://github.com/cedricziel/folio/issues/634)) ([1767bfd](https://github.com/cedricziel/folio/commit/1767bfda3ec571e6818bed20cda0c8af4aa3dd66))
* **workflows:** show safe member workflow activity ([#622](https://github.com/cedricziel/folio/issues/622)) ([3f37447](https://github.com/cedricziel/folio/commit/3f37447c13fd93e19cfbd2b17ed97a4554a96840))
* **workflows:** show vault members safe run summaries ([1bfd750](https://github.com/cedricziel/folio/commit/1bfd7508d5ce2a88b88d04f9c670f1aee1b8d28f))


### Bug Fixes

* **api:** regenerate the ordered workflow schema ([07cf149](https://github.com/cedricziel/folio/commit/07cf14982467fcfe373a1679349f5f646ed29447))
* **apple:** keep 27.2 test coverage when the CI host is older ([#640](https://github.com/cedricziel/folio/issues/640)) ([b4b0a4f](https://github.com/cedricziel/folio/commit/b4b0a4f66740b13c22fd71f1ac2188c319e5229e))
* **apple:** keep date offsets out of mixed trigger selections ([b97f3c2](https://github.com/cedricziel/folio/commit/b97f3c222e5d8ad770a0ff55332a4baf30288147))
* **apple:** keep predicate edits while choosing another trigger ([986769e](https://github.com/cedricziel/folio/commit/986769e034cdc948e5eb80848783269281ddc6b0))
* **apple:** preserve curved strokes in PDF markup ([a8a38db](https://github.com/cedricziel/folio/commit/a8a38db34c4dc83939f0866ed539ead38ce7fa53))
* **apple:** preserve metadata conditions with workflow trigger picker ([9fba27f](https://github.com/cedricziel/folio/commit/9fba27fd0745c12b279f668a286c2f2dd51f690b))
* **apple:** reconcile picker with merged metadata coverage ([523ed5e](https://github.com/cedricziel/folio/commit/523ed5e8a7941009f3114726bd2b04383d301846))
* **apple:** refresh file history after a revision conflict ([3126db6](https://github.com/cedricziel/folio/commit/3126db620edde6a69d96c91c9f05bcdb01302f6e))
* **apple:** release PDF markup canvases between pages ([acd5fbb](https://github.com/cedricziel/folio/commit/acd5fbb10e4b5e1dd57eea2557a5fb5dbd96ec38))
* **apple:** retain labels for every saved workflow trigger ([9786fb3](https://github.com/cedricziel/folio/commit/9786fb35f7eb61ac3692ae4d1712e3b6a9bee930))
* **apple:** retain newer workflow state after a delayed save ([555277d](https://github.com/cedricziel/folio/commit/555277d44bffd3a9fd94d07746e7aed5ec55fc28))
* **apple:** run the 27.2 test suite when the CI host is older ([06086ae](https://github.com/cedricziel/folio/commit/06086ae42203198b1c1fea250696df1ec5ef6adf))
* **file-provider:** keep newer snapshot after capture failure ([b28d34a](https://github.com/cedricziel/folio/commit/b28d34a1179fc5445aba7d0671138ca6315b7cc3))
* **saved-views:** preserve exact custom field filters ([bf828bc](https://github.com/cedricziel/folio/commit/bf828bcfadd979e53857e846f48026f64207f08d))
* **uploads:** preserve receipts after immediate workflow trash ([2191e23](https://github.com/cedricziel/folio/commit/2191e236b51cab83f7ff2157fa96e2ad505bb25f))
* **web:** keep revision conflicts visible below the toolbar ([f4cb289](https://github.com/cedricziel/folio/commit/f4cb289d596ebf176a5ab3702d727041f9560e96))
* **web:** refresh file history after a revision conflict ([5573878](https://github.com/cedricziel/folio/commit/5573878ee9dbbb4e3ffa416854cb7d96b3346fcc))
* **workflows:** guard native trigger edits by revision ([bdd0c28](https://github.com/cedricziel/folio/commit/bdd0c28cbd97183e35230f18f3f8c7572937d675))
* **workflows:** harden ordered document action completion ([8b5dc3d](https://github.com/cedricziel/folio/commit/8b5dc3db17494b7b2526fcd329dc5acf799c6b1d))
* **workflows:** keep installed Apple trigger choices compatible ([216eb99](https://github.com/cedricziel/folio/commit/216eb99e42f8362d87d3b0084cb416d8d6022f00))
* **workflows:** keep installed Apple trigger choices compatible ([#617](https://github.com/cedricziel/folio/issues/617)) ([cc2bfd7](https://github.com/cedricziel/folio/commit/cc2bfd74798e1f86ba2560f92e84225a342f4df3))
* **workflows:** preserve explicit clock conversion and resume semantics ([b331c71](https://github.com/cedricziel/folio/commit/b331c71c5381d6d9683a77237cf6ef1ee56579fc))
* **workflows:** preserve trigger order in read-only views ([c76d448](https://github.com/cedricziel/folio/commit/c76d4480df7dbca50c5cbf80b981a319d73c98ce))
* **workflows:** reconcile scheduling with current main ([7d34de7](https://github.com/cedricziel/folio/commit/7d34de7b8921ca05d9f749518f4c1c797685770d))
* **workflows:** resume saved date pages before bounded catch-up ([f7f67ba](https://github.com/cedricziel/folio/commit/f7f67babc870ad3243726604d8363dfefde87429))
* **workflows:** retain predicates when only the trigger changes ([0a071ce](https://github.com/cedricziel/folio/commit/0a071ce24675ead8f24bea734e62ee36d5835c14))
* **workflows:** retry runs after stale progress saves ([548a363](https://github.com/cedricziel/folio/commit/548a363c2c8c56a86ac2a67b0c0c566349e0d23e))
* **workflows:** settle exhausted queue leases atomically ([a53b88f](https://github.com/cedricziel/folio/commit/a53b88f66c410e5869ce08964f24a7a5ccd51906))
* **workflows:** settle exhausted queue leases atomically ([#619](https://github.com/cedricziel/folio/issues/619)) ([6412821](https://github.com/cedricziel/folio/commit/6412821ea4afcb93d2285ee30e5b99adbc16ec0b))
* **workflows:** sync persisted retry attempts before saving ([7068b33](https://github.com/cedricziel/folio/commit/7068b336840ac11be5934de720f0e1c2d32cfc4b))


### Miscellaneous Chores

* **apple:** require iOS and macOS 27.2 ([57b8927](https://github.com/cedricziel/folio/commit/57b8927390fee608e79446e2b244e1474bf1922c))
* **apple:** require SDK and OS 27.2 ([#605](https://github.com/cedricziel/folio/issues/605)) ([8eb4ef0](https://github.com/cedricziel/folio/commit/8eb4ef0aac164881f10952aa2a9b220cd15d7a79))

## [0.18.1](https://github.com/cedricziel/folio/compare/v0.18.0...v0.18.1) (2026-11-23)


### Bug Fixes

* **web:** standardize select styling across themes ([d40b272](https://github.com/cedricziel/folio/commit/d40b272ec1fc6cc139bd38bb86151ce9827f4a1b))
* **web:** standardize select styling across themes ([#599](https://github.com/cedricziel/folio/issues/599)) ([ddbda57](https://github.com/cedricziel/folio/commit/ddbda5766c048a541c78f1669f91708f9494dea9))

## [0.18.0](https://github.com/cedricziel/folio/compare/v0.17.0...v0.18.0) (2026-11-23)


### Features

* **ai:** make the provider request timeout a pipeline setting ([8990d36](https://github.com/cedricziel/folio/commit/8990d36221c7424a25a627a87c99d060da731cdd))
* **api:** export portable document bundles ([d483fc8](https://github.com/cedricziel/folio/commit/d483fc83e4b590b33979e0a4c4de4e83e9883c03))
* **api:** export portable document bundles ([#576](https://github.com/cedricziel/folio/issues/576)) ([e293cb7](https://github.com/cedricziel/folio/commit/e293cb70330d250f79ee51dfb30def99e3dce936))
* **api:** expose typed metadata definitions and options ([887e53e](https://github.com/cedricziel/folio/commit/887e53ec35c3480d905ac7018f92242259b7565e))
* **api:** expose typed metadata definitions and options ([#521](https://github.com/cedricziel/folio/issues/521)) ([a407b2c](https://github.com/cedricziel/folio/commit/a407b2ce4fbb8bf039c599073c93d550011e2f40))
* **api:** find documents by exact metadata values ([638aca3](https://github.com/cedricziel/folio/commit/638aca3ba240a6d6adb53d2fbde4aa11002387c9))
* **api:** find documents by exact metadata values ([#531](https://github.com/cedricziel/folio/issues/531)) ([fd62cea](https://github.com/cedricziel/folio/commit/fd62cea3fee4d97928b2321c34acad6397bee68b))
* **api:** list and download document file revisions ([d18c32c](https://github.com/cedricziel/folio/commit/d18c32c0f783437be3b0519fdc9692d515fc1a89))
* **api:** list and download document file revisions ([#511](https://github.com/cedricziel/folio/issues/511)) ([9c781f2](https://github.com/cedricziel/folio/commit/9c781f25d95b31198e4a6d9623048743e8bb52da))
* **api:** read and patch typed document metadata ([334f006](https://github.com/cedricziel/folio/commit/334f006f49fd1c62410e2aec32b16cb1d30d319d))
* **api:** read and patch typed document metadata ([#528](https://github.com/cedricziel/folio/issues/528)) ([88d8491](https://github.com/cedricziel/folio/commit/88d8491e6c948aee11bc8b2e19dbf7e9fa7bf8c9))
* **api:** return scoped processing stage summaries ([72db962](https://github.com/cedricziel/folio/commit/72db9625bec7dac1766ea93ff28a9dc2ad80a98d))
* **apple:** add authenticated management requests ([8c924d1](https://github.com/cedricziel/folio/commit/8c924d1c1d4158d11af34990c8253f6d640c1171))
* **apple:** add authenticated management requests ([#512](https://github.com/cedricziel/folio/issues/512)) ([a459763](https://github.com/cedricziel/folio/commit/a45976377c5db81f965532d9cdbf7729a58c1e1d))
* **apple:** add native vault management ([345b51c](https://github.com/cedricziel/folio/commit/345b51ccbcbf37a13967d9962fa646ccbe9a3658))
* **apple:** add native vault management ([#516](https://github.com/cedricziel/folio/issues/516)) ([6521df4](https://github.com/cedricziel/folio/commit/6521df47bc88c7d76777035e089b9e33813d4a8d))
* **apple:** manage and edit custom fields in the selected vault ([5441d65](https://github.com/cedricziel/folio/commit/5441d650f98c91be6b663bf0606003becb73a028))
* **apple:** manage and edit custom fields in the selected vault ([#547](https://github.com/cedricziel/folio/issues/547)) ([4538504](https://github.com/cedricziel/folio/commit/45385041cd52922089f347c70cb26b5e559e17d7))
* **apple:** manage ingestion source lifecycle ([d4939f8](https://github.com/cedricziel/folio/commit/d4939f8ffef38c715c23424d744b5dc50b55c689))
* **apple:** manage ingestion source lifecycle ([#513](https://github.com/cedricziel/folio/issues/513)) ([7aa497b](https://github.com/cedricziel/folio/commit/7aa497b4ffec5b5c685ae90b79fc118acd415e0b))
* **apple:** manage workflow lifecycle and retained history ([dd64e27](https://github.com/cedricziel/folio/commit/dd64e27308cbb3fc373a9d262987e67b37563667))
* **apple:** manage workflow lifecycle and retained history ([#515](https://github.com/cedricziel/folio/issues/515)) ([af2919f](https://github.com/cedricziel/folio/commit/af2919f39c767bb076346b32e8db3785dda548c0))
* **apple:** read and write typed metadata through the generated client ([fe7e5e7](https://github.com/cedricziel/folio/commit/fe7e5e743bcc23b9736a94e46309cfea91682889))
* **apple:** read and write typed metadata through the generated client ([#545](https://github.com/cedricziel/folio/issues/545)) ([efe9881](https://github.com/cedricziel/folio/commit/efe988170052929b0f6ffa8f6428b9be2461f0cf))
* **archival:** add document PDF/A controls and downloads ([2d5ddce](https://github.com/cedricziel/folio/commit/2d5ddce0f4868a21349a2b6651f660124f8adf53))
* **archival:** add document PDF/A controls and downloads ([#585](https://github.com/cedricziel/folio/issues/585)) ([d6d8f5c](https://github.com/cedricziel/folio/commit/d6d8f5c96aab41ce850457abc2e596854f1d3b60))
* **archival:** generate and validate document PDF/A copies ([3f74659](https://github.com/cedricziel/folio/commit/3f74659b1651e494d2594bbaa1c5f93bcbc2fbaa))
* **archival:** generate and validate document PDF/A copies ([#571](https://github.com/cedricziel/folio/issues/571)) ([c3b8095](https://github.com/cedricziel/folio/commit/c3b8095af8a4ad1a52b8c9b17a06d5d6f80ddd74))
* **archival:** generate PDF/A copies in the background ([f9358e1](https://github.com/cedricziel/folio/commit/f9358e18defe00a4135a6c0a1912eeec760da95f))
* **archival:** generate PDF/A copies in the background ([#582](https://github.com/cedricziel/folio/issues/582)) ([35504f1](https://github.com/cedricziel/folio/commit/35504f1be52e80053a5e67661d1d10655013b9f5))
* **archival:** persist revision-bound archive attempts ([80122ad](https://github.com/cedricziel/folio/commit/80122ad00b3e3c3cc9a7fd397c5dec444a36c235))
* **archival:** persist revision-bound artifacts ([#568](https://github.com/cedricziel/folio/issues/568)) ([95c7c4f](https://github.com/cedricziel/folio/commit/95c7c4f02e5555d9e4a03dd38cf28791f8e73081))
* **auth:** negotiate explicit vault management consent ([4ded408](https://github.com/cedricziel/folio/commit/4ded408a5d5b226a6d4b8aa56b9dd9f2f2c63b55))
* **auth:** negotiate explicit vault management consent ([#510](https://github.com/cedricziel/folio/issues/510)) ([4c7310c](https://github.com/cedricziel/folio/commit/4c7310c2519b3b0bcd6805fbedba4fca7d1d599f))
* **config:** read ai.request_timeout_secs from config.toml and the environment ([1e0731b](https://github.com/cedricziel/folio/commit/1e0731bd015ed58e3e2338890a00ca145cfa7b2d))
* **database:** reserve revision publication keys per document ([8b8e228](https://github.com/cedricziel/folio/commit/8b8e228004f184d60b4dece958211447bb32651f))
* **documents:** persist verified original file revisions ([5e00fdc](https://github.com/cedricziel/folio/commit/5e00fdc89577d6c2ac6518a4bc5e2ffb1df48726))
* **documents:** persist verified original file revisions ([#504](https://github.com/cedricziel/folio/issues/504)) ([a37989a](https://github.com/cedricziel/folio/commit/a37989a875eb96e81ca90c0fcd251e7aa40a1553))
* **events:** prepare replacement and restore occurrences ([a78a927](https://github.com/cedricziel/folio/commit/a78a92791975bb24946a6b996651601e9507a7fc))
* **import:** persist verified Paperless original revisions ([64e9b80](https://github.com/cedricziel/folio/commit/64e9b80ee7b493956bd434cebf1ecb7748554af2))
* **import:** persist verified Paperless original revisions ([#527](https://github.com/cedricziel/folio/issues/527)) ([b176a30](https://github.com/cedricziel/folio/commit/b176a304513d46b98bddfc709131155d2fcde963))
* **import:** retain archival files with their original revision ([7450df4](https://github.com/cedricziel/folio/commit/7450df4cc938a2702a9e2f032edf4bdc39956785))
* **import:** retain archival files with their original revision ([#570](https://github.com/cedricziel/folio/issues/570)) ([8550a6d](https://github.com/cedricziel/folio/commit/8550a6dc56df29858752e71b1ab9c38753378b63))
* **ingest:** define outcome workflow trigger catalog ([4fa840f](https://github.com/cedricziel/folio/commit/4fa840fa08bbe04776e47840f3c44a59b5e9cec6))
* **ingest:** define outcome workflow trigger catalog ([#523](https://github.com/cedricziel/folio/issues/523)) ([f78ee29](https://github.com/cedricziel/folio/commit/f78ee29ec89457d8a5835284b1bda2cb34f7cf5a))
* **previews:** read committed processing thumbnails ([dafc0fa](https://github.com/cedricziel/folio/commit/dafc0fab82d3c8b43f974f08436295ae3c016cf4))
* **previews:** read committed processing thumbnails ([#509](https://github.com/cedricziel/folio/issues/509)) ([8a2c278](https://github.com/cedricziel/folio/commit/8a2c278a3681b8431edd47aa974522e2c7ca723b))
* **processing:** bind restore and reprocess to the current original ([9c44cbf](https://github.com/cedricziel/folio/commit/9c44cbf2c9406df0ffd9094f3cf84b1e900a763e))
* **processing:** bind restore and reprocess to the current original ([#555](https://github.com/cedricziel/folio/issues/555)) ([160bcf3](https://github.com/cedricziel/folio/commit/160bcf3962d21fa3f7afeb36e2b0e7b8397d933d))
* **processing:** fence thumbnail and embedding outcomes ([01932b3](https://github.com/cedricziel/folio/commit/01932b3681c61bd780f9e45a5a9283978c24b3d6))
* **processing:** fence thumbnail and embedding outcomes ([#517](https://github.com/cedricziel/folio/issues/517)) ([c28a4a9](https://github.com/cedricziel/folio/commit/c28a4a9fdac09ace5584fe00d69ef86cd2be981c))
* **queue:** bind stage planning to the current revision ([cfd2007](https://github.com/cedricziel/folio/commit/cfd2007883c79f22773c42d3b10de5df3e12e9c7))
* **queue:** define revision-bound job payloads ([afeea4f](https://github.com/cedricziel/folio/commit/afeea4f43cfb3940e24328edaa32b87f1621d630))
* **queue:** define revision-bound job payloads ([#532](https://github.com/cedricziel/folio/issues/532)) ([f5e68c4](https://github.com/cedricziel/folio/commit/f5e68c46c503588241c269ce0e15048c8d38f8cd))
* **queue:** dispatch claimed work by revision ([3405dfe](https://github.com/cedricziel/folio/commit/3405dfe0b52fc04e463bc52b54ac519168c517ba))
* **queue:** read the original bound to a revision job ([#544](https://github.com/cedricziel/folio/issues/544)) ([c8f155a](https://github.com/cedricziel/folio/commit/c8f155af571911e8b0077458dad452bc93cf1adf))
* **queue:** scope stage plans and embeddings to the original revision ([#540](https://github.com/cedricziel/folio/issues/540)) ([14c01ae](https://github.com/cedricziel/folio/commit/14c01ae488341a04ca73a00c8cbfbaa139f3974f))
* **revisions:** bind publication receipts to their requests ([c509403](https://github.com/cedricziel/folio/commit/c5094037b6dd6bae8cf90e7a2b9df59d97c90557))
* **revisions:** publish verified originals in one transaction ([#552](https://github.com/cedricziel/folio/issues/552)) ([57b8af5](https://github.com/cedricziel/folio/commit/57b8af5ac16cd1efece1d77740207d4c3784cb24))
* **revisions:** publish verified originals transactionally ([2c95526](https://github.com/cedricziel/folio/commit/2c95526b07b0f61103ccdcdfb1179a64c6ebd816))
* **revisions:** stage and verify replacement originals ([c1d4994](https://github.com/cedricziel/folio/commit/c1d4994914502a4cd0d1fd67bec729b06abc76f7))
* **revisions:** verify staged replacement bytes before publication ([#554](https://github.com/cedricziel/folio/issues/554)) ([57a7c3f](https://github.com/cedricziel/folio/commit/57a7c3f8ab35f1b9941f257acdc540e4621a37e6))
* **saved-views:** save the Inbox on web and Apple ([b017b2a](https://github.com/cedricziel/folio/commit/b017b2a767eb603622c167bcbcdbdbfc62e5087b))
* **saved-views:** save the Inbox on web and Apple ([#519](https://github.com/cedricziel/folio/issues/519)) ([5e8ea3b](https://github.com/cedricziel/folio/commit/5e8ea3b7ae29946beb2701020dd56b2196bee383))
* **search:** compose exact metadata with document filters ([f5ca132](https://github.com/cedricziel/folio/commit/f5ca1324329132f2b07816bdda1dd38a47e60b05))
* **search:** compose exact metadata with document filters ([#542](https://github.com/cedricziel/folio/issues/542)) ([68c12da](https://github.com/cedricziel/folio/commit/68c12daca8375095dc32321ea3254e561834bf38))
* **search:** persist revision identity on claimed embeddings ([262a68e](https://github.com/cedricziel/folio/commit/262a68e23c7063ac6b662bc02b7760e1d1a6f4a5))
* **settings:** edit the AI request timeout on /settings ([2b82a34](https://github.com/cedricziel/folio/commit/2b82a34e91b66daa2fadf0569f7e0a45417ccde3))
* **ui:** show processing retries and failures in document detail ([7806913](https://github.com/cedricziel/folio/commit/7806913f4e749a67be56e61f2cbc079754d71035))
* **ui:** show processing retries and failures in document detail ([#524](https://github.com/cedricziel/folio/issues/524)) ([43411f2](https://github.com/cedricziel/folio/commit/43411f22d3a8d2653c1caccbc0f69f0d129b86e6))
* **web:** edit entry workflow occurrence filters ([a3ea107](https://github.com/cedricziel/folio/commit/a3ea10791792af2a6c8cd6f66cbf1ea0057aa414))
* **web:** edit typed custom fields in the document inspector ([e38415c](https://github.com/cedricziel/folio/commit/e38415cda8db9bd9859494adfc23f64e632c0bce))
* **web:** edit typed custom fields in the document inspector ([#539](https://github.com/cedricziel/folio/issues/539)) ([6ece93e](https://github.com/cedricziel/folio/commit/6ece93e3ff15e618498c20b3a72a25d857f68460))
* **web:** manage custom fields and select options ([248779c](https://github.com/cedricziel/folio/commit/248779c95a870b0837849f0f9a991d432a46cfb3))
* **web:** manage custom fields and select options ([#535](https://github.com/cedricziel/folio/issues/535)) ([8d25eda](https://github.com/cedricziel/folio/commit/8d25edafa5a8356deed46193a278dd38c5ef6021))
* **web:** show document file history ([#595](https://github.com/cedricziel/folio/issues/595)) ([52d54eb](https://github.com/cedricziel/folio/commit/52d54ebf275fb59aa21bc33558c1d36458b65d19))
* **web:** show file history in the document viewer ([952001c](https://github.com/cedricziel/folio/commit/952001c0edff078004a14a5cc9903564e4489a20))
* **web:** show file verification and revision attribution ([a3f1727](https://github.com/cedricziel/folio/commit/a3f172747c017b3349134da90d4742f27565ff6a))
* **workflows:** advertise captured condition fields ([#586](https://github.com/cedricziel/folio/issues/586)) ([9bae476](https://github.com/cedricziel/folio/commit/9bae4762807dec6ed1933bb60c9e613b88dad42e))
* **workflows:** advertise snapshot-backed condition fields ([a093cf1](https://github.com/cedricziel/folio/commit/a093cf118fa17279be627bf53f23e55470c6f4d0))
* **workflows:** advertise source match fields ([7badf9a](https://github.com/cedricziel/folio/commit/7badf9a5c277ea7ddde928509eab49117af56951))
* **workflows:** define processing outcome trigger catalog ([2ee7a8b](https://github.com/cedricziel/folio/commit/2ee7a8b74526a56796245896c0e9d9748467b7f3))
* **workflows:** define processing outcome trigger catalog ([#499](https://github.com/cedricziel/folio/issues/499)) ([a6e7310](https://github.com/cedricziel/folio/commit/a6e7310cb752de30c7dfd2c3837fcdd52871ab85))
* **workflows:** deliver authorized ingestion outcomes ([1564f85](https://github.com/cedricziel/folio/commit/1564f8529ce3796ccbd1c13d95302d4276dfafa3))
* **workflows:** deliver authorized ingestion outcomes ([#536](https://github.com/cedricziel/folio/issues/536)) ([7fe38d7](https://github.com/cedricziel/folio/commit/7fe38d74032692eb3cd5025946fd24abbb0ae35f))
* **workflows:** dispatch captured processing outcomes ([54b2e3a](https://github.com/cedricziel/folio/commit/54b2e3a3870502108888f8a20b171247a964a00d))
* **workflows:** dispatch captured processing outcomes ([#541](https://github.com/cedricziel/folio/issues/541)) ([9f4eee9](https://github.com/cedricziel/folio/commit/9f4eee950f18328098aed56adda4427c3e1fa818))
* **workflows:** dispatch custom metadata occurrences ([5da4321](https://github.com/cedricziel/folio/commit/5da43213023a1e64b0183a1ffb4f7825fe723ad5))
* **workflows:** dispatch custom metadata occurrences ([#543](https://github.com/cedricziel/folio/issues/543)) ([d7fd2b1](https://github.com/cedricziel/folio/commit/d7fd2b14a7833f66edf6118c4b7b7e9f8b71f593))
* **workflows:** dispatch document lifecycle triggers ([58d5a3b](https://github.com/cedricziel/folio/commit/58d5a3bf0dd8851fa1e2b36719c43f3a29adc6de))
* **workflows:** dispatch document lifecycle triggers ([#538](https://github.com/cedricziel/folio/issues/538)) ([d53c2c3](https://github.com/cedricziel/folio/commit/d53c2c3e8434398c09251c416b3c3009dd4fab7e))
* **workflows:** dispatch note and comment occurrences ([b930ca7](https://github.com/cedricziel/folio/commit/b930ca7971b894206b14da99cdcfaab36e08dd5f))
* **workflows:** edit nested conditions on the web ([77c4797](https://github.com/cedricziel/folio/commit/77c479746e20fc4a5f12300746abb200c8cad2e9))
* **workflows:** edit nested conditions on the web ([#580](https://github.com/cedricziel/folio/issues/580)) ([ac75b47](https://github.com/cedricziel/folio/commit/ac75b47050dd5e23c8618dc69b369692cdaf5d86))
* **workflows:** expose the shared trigger catalog to builders ([5840dbf](https://github.com/cedricziel/folio/commit/5840dbffba77635650a2ca27e8a833253780a702))
* **workflows:** expose the shared trigger catalog to builders ([#533](https://github.com/cedricziel/folio/issues/533)) ([bf2bbf6](https://github.com/cedricziel/folio/commit/bf2bbf627239ed6406967604f32a50a581f10756))
* **workflows:** match exact custom field transitions ([e18db27](https://github.com/cedricziel/folio/commit/e18db27f6a4f1006116f2e8dd898bca690f9e846))
* **workflows:** match exact custom field transitions ([#551](https://github.com/cedricziel/folio/issues/551)) ([46906c8](https://github.com/cedricziel/folio/commit/46906c8ff82a8c19bae624efc18a288f7e941325))
* **workflows:** publish enable and disable transitions ([0ffe7c5](https://github.com/cedricziel/folio/commit/0ffe7c54764cbed46648976f00e6a08a3d890d61))
* **workflows:** publish enable and disable transitions ([#587](https://github.com/cedricziel/folio/issues/587)) ([0e860de](https://github.com/cedricziel/folio/commit/0e860dea39ec19c80558693ebcbda6b48d56619b))
* **workflows:** publish terminal run outcomes transactionally ([a25e31c](https://github.com/cedricziel/folio/commit/a25e31c75a6694d461811ca0ce24ef812d44cbd0))
* **workflows:** publish terminal run outcomes transactionally ([#588](https://github.com/cedricziel/folio/issues/588)) ([8bbd06b](https://github.com/cedricziel/folio/commit/8bbd06ba690395edef91f584870e697d2bd857ae))
* **workflows:** trigger on document note and comment changes ([#522](https://github.com/cedricziel/folio/issues/522)) ([6d7e5ae](https://github.com/cedricziel/folio/commit/6d7e5ae84c58032e55137a17bb8943c90549afb7))


### Bug Fixes

* **ai:** bound provider HTTP requests with connect and request timeouts ([9e922ab](https://github.com/cedricziel/folio/commit/9e922ab8ae7839188efb4aef4cd03c4b62326ee5))
* **ai:** bound provider requests and PDF/OCR subprocesses with timeouts ([#482](https://github.com/cedricziel/folio/issues/482)) ([5349303](https://github.com/cedricziel/folio/commit/5349303c83dd720576966a3fab982174e10b5dcb)), closes [#159](https://github.com/cedricziel/folio/issues/159)
* **ai:** cap the PDF page-scaled limit, keep the group kill on pipe errors, share the pdfinfo limit ([abd99d9](https://github.com/cedricziel/folio/commit/abd99d9ea462b73ffd3719181a9b97c667b7c96c))
* **ai:** kill PDF and OCR subprocesses that run past five minutes ([a3971e9](https://github.com/cedricziel/folio/commit/a3971e934cce5ae1b9bb627bd0febc808ef9b757))
* **ai:** kill the whole process group when a tool times out or is cancelled ([6c55d77](https://github.com/cedricziel/folio/commit/6c55d778fffb848224fbe5647fb031f1ac62c63d))
* **ai:** scale the PDF rendering time limit with page count ([b99ebb1](https://github.com/cedricziel/folio/commit/b99ebb1ba1a3fe7521e5abf2d482d418e0805e6b))
* **api:** admit read tokens on revision history routes ([e835684](https://github.com/cedricziel/folio/commit/e835684df96bf9667d7caf48b7fea5fbb1f41b90))
* **api:** require explicit metadata values in OpenAPI ([0de0ee0](https://github.com/cedricziel/folio/commit/0de0ee0636dcd24a186d04979bf4552a82b1ac4f))
* **api:** return 400 for malformed metadata values ([03df983](https://github.com/cedricziel/folio/commit/03df98311daf86ba4590592e4cb4a85fe555220d))
* **apple:** cancel a pending saved-view load when the sidebar choice changes ([3cec8fb](https://github.com/cedricziel/folio/commit/3cec8fb05aef540a8f8b6d8650e9a1d2a01e5124))
* **apple:** cancel File Provider downloads when Files cancels ([9927105](https://github.com/cedricziel/folio/commit/9927105f430cde6e4486140224cbb1d156d23b81))
* **apple:** cancel File Provider downloads when Files cancels ([#500](https://github.com/cedricziel/folio/issues/500)) ([104db17](https://github.com/cedricziel/folio/commit/104db176b3add4890bb7ecbac24c54b271661a7b))
* **apple:** choose metadata calendar dates with a date picker ([28bec9f](https://github.com/cedricziel/folio/commit/28bec9f5fd51324bca42d65c4f1cb0c89588d1c8))
* **apple:** keep ingestion management below library navigation ([6dccd57](https://github.com/cedricziel/folio/commit/6dccd57cf28668b2135447d76b0a890cbe399582))
* **apple:** keep telemetry SDK waits off Swift executor ([48edcb2](https://github.com/cedricziel/folio/commit/48edcb2653187103a11de8ed26a2690dc1ce7f73))
* **apple:** keep telemetry SDK waits off Swift executor ([#594](https://github.com/cedricziel/folio/issues/594)) ([7419fa8](https://github.com/cedricziel/folio/commit/7419fa8ce3bee7c224ace9846481d3ce68c3fb08))
* **apple:** keep the pending saved view selected while it loads ([8bd2c0e](https://github.com/cedricziel/folio/commit/8bd2c0e66c965a605a033b3c2e5b3d0820d7412d))
* **apple:** keep the user signed in when a token refresh hits a 5xx or network failure ([5bccc3f](https://github.com/cedricziel/folio/commit/5bccc3fe3430e7188f161124c1859b7eb1142f0d))
* **apple:** keep the user signed in when token refresh fails transiently ([#475](https://github.com/cedricziel/folio/issues/475)) ([b1ce53f](https://github.com/cedricziel/folio/commit/b1ce53fbefbd19e0c208fe5adba89d19535a2297))
* **apple:** load vaults whose role this app does not know ([4d36fb5](https://github.com/cedricziel/folio/commit/4d36fb534189ead6ea4a056f0a94376a2f5e41bc))
* **apple:** load vaults whose role this app does not know ([#477](https://github.com/cedricziel/folio/issues/477)) ([0dde006](https://github.com/cedricziel/folio/commit/0dde00617c9b333b054811eff9ff077681bd1846))
* **apple:** make workflow lifecycle services sendable ([2527871](https://github.com/cedricziel/folio/commit/25278711b86dc6bddcb91c4070422de383dc5e21))
* **apple:** name the cause of a failed connection ([c3a7cfe](https://github.com/cedricziel/folio/commit/c3a7cfeb6555973058b4485bd0722041c6391213))
* **apple:** name the cause of a failed connection ([#489](https://github.com/cedricziel/folio/issues/489)) ([82cddf3](https://github.com/cedricziel/folio/commit/82cddf358c47ead987c4b4acc1d5ae689d72537d))
* **apple:** open saved views from the iPhone sidebar on every tap ([38c754d](https://github.com/cedricziel/folio/commit/38c754d1d70feef85108a0bba3bf65f3438f57e1))
* **apple:** open saved views from the iPhone sidebar on every tap ([#486](https://github.com/cedricziel/folio/issues/486)) ([392d672](https://github.com/cedricziel/folio/commit/392d6723a25b30ca35f918a77c6c7fef055ea00e))
* **apple:** preserve credentials after empty token replies ([a124c2a](https://github.com/cedricziel/folio/commit/a124c2adc15e8823a0b819dc9d4d016f7936face))
* **apple:** preserve saved-view review and date filters ([9ad15cd](https://github.com/cedricziel/folio/commit/9ad15cdb1616f1f27cff6101f6f600cad7516e09))
* **apple:** preserve saved-view review and date filters ([#501](https://github.com/cedricziel/folio/issues/501)) ([b1a9ef8](https://github.com/cedricziel/folio/commit/b1a9ef88acc44fecad7aa762fd53d3ee091e684f))
* **apple:** preserve the current saved-view selection request ([bbecd7c](https://github.com/cedricziel/folio/commit/bbecd7c2f30b109bc7aea7ced883a16e078a43bf))
* **apple:** report certificate failures to Files as connection errors ([55a0e7d](https://github.com/cedricziel/folio/commit/55a0e7d4f643b22059e67d2414019afe6e5922e7))
* **apple:** report sign-in exchange failures in plain words and refresh after a failed restore ([4ae3224](https://github.com/cedricziel/folio/commit/4ae3224d5211ebee35b5669fe6a2860768db0162))
* **apple:** separate TLS, client certificate, redirect and port causes ([4e9aad7](https://github.com/cedricziel/folio/commit/4e9aad7f98feb988e5988d48ec6ebffd058e52c8))
* **apple:** serialize metadata snapshot reloads and saves ([941ef43](https://github.com/cedricziel/folio/commit/941ef43ecaccd4810185dc3c48114aba640a7328))
* **apple:** show custom field requirements in the manager ([41c3846](https://github.com/cedricziel/folio/commit/41c38467065839652b3fdb43691fc6dece721da6))
* **apple:** sign out on any definitive OAuth refusal and keep proxy answers off the API error path ([f7183e6](https://github.com/cedricziel/folio/commit/f7183e6bd4a9545c1c606d883f224d5a152cc1dc))
* **archival:** bound downloads through response completion ([2673088](https://github.com/cedricziel/folio/commit/2673088eb80aec66abf648713fcc53400217b163))
* **archival:** fence vault deletion and clarify retained output cleanup ([fb6c42b](https://github.com/cedricziel/folio/commit/fb6c42b25405d343b876f43437b8be45e3fe87fd))
* **archival:** flatten transparent PNGs before OCR ([d838bde](https://github.com/cedricziel/folio/commit/d838bdeabfb23200cdf788ce498e1ef6e9904113))
* **archival:** OCR scanned regions on mixed PDF pages ([e7ea260](https://github.com/cedricziel/folio/commit/e7ea2603cde4a90601381981001a55b73a2236f5))
* **archival:** offer web retry after lifecycle interruptions ([9cf9fb1](https://github.com/cedricziel/folio/commit/9cf9fb199f11453fdc3872ea23b18f451d02c27b))
* **archival:** persist artifact keys and exercise supported restores ([633b775](https://github.com/cedricziel/folio/commit/633b7750271c5755664d69bbd20205d4c61a2e3c))
* **archival:** preserve cleanup across document purge ([1ddaf68](https://github.com/cedricziel/folio/commit/1ddaf68466012f32f808b1989e7aa95b440f3329))
* **archival:** preserve subprocess resource limits ([d5e00fb](https://github.com/cedricziel/folio/commit/d5e00fb348075405e0c53d751724a79fed2c7bf7))
* **archival:** remove abandoned local staging files ([f3e2272](https://github.com/cedricziel/folio/commit/f3e22722662829c8156b8f7200177127744f159a))
* **archival:** restrict OCR redo to raster pages ([60755b6](https://github.com/cedricziel/folio/commit/60755b6b3571f3b38f9c53608cfb781be009c7ec))
* **archival:** retain download slots with emitted allocations ([fd69455](https://github.com/cedricziel/folio/commit/fd6945599612174233456a4571d1244598f17d1d))
* **ci:** allow both Xcode 27 navigation suites to finish ([9070394](https://github.com/cedricziel/folio/commit/90703947195ea863dc5d468c4096a1ac1b321691))
* **ci:** allow both Xcode 27 navigation suites to finish ([9f5fc43](https://github.com/cedricziel/folio/commit/9f5fc43cf85026e866b916ca34424dc760d52bdd))
* **config:** reject an AI request timeout outside 1 to 3600 seconds ([86420e6](https://github.com/cedricziel/folio/commit/86420e6fdc37d7484afaefae93f82952d5216dd9))
* **db:** log when a migration waits on another process, tighten WAL docs ([9dca9cb](https://github.com/cedricziel/folio/commit/9dca9cbabee170e5877514132967bdb66bec455c))
* **db:** run file-backed SQLite in WAL mode with a busy timeout ([5bf57cc](https://github.com/cedricziel/folio/commit/5bf57cc5d042b18faa49ae3eb21cd6c1b6280b4d))
* **db:** run file-backed SQLite in WAL mode with a busy timeout ([#478](https://github.com/cedricziel/folio/issues/478)) ([124cd2e](https://github.com/cedricziel/folio/commit/124cd2e4bdaa0cd96022d43cad47791935da5bbe)), closes [#461](https://github.com/cedricziel/folio/issues/461)
* **db:** serialize SQLite migrations with a directory lock under WAL ([49ae2ac](https://github.com/cedricziel/folio/commit/49ae2ac9415e22a6aa36ffe6636bafeea1133100))
* **events:** bound outbox replay payload bytes ([82b1c66](https://github.com/cedricziel/folio/commit/82b1c662c702c076f5ed4edbfc83e7bdecf7971a))
* **events:** bound outbox replay payload bytes ([#520](https://github.com/cedricziel/folio/issues/520)) ([b683973](https://github.com/cedricziel/folio/commit/b6839736900776dc962423854071634a536835ad))
* **ingest:** reject outcome writes for trashed sources ([8972f10](https://github.com/cedricziel/folio/commit/8972f1085784a9ecaad815d3c31c5a996c5cf0e4))
* **ingest:** reject outcome writes for trashed sources ([#502](https://github.com/cedricziel/folio/issues/502)) ([a9bb122](https://github.com/cedricziel/folio/commit/a9bb122a364e764bedb0c8bc927311ebaf4225b3))
* **lifecycle:** retain source history and show change attribution ([#518](https://github.com/cedricziel/folio/issues/518)) ([577d7e9](https://github.com/cedricziel/folio/commit/577d7e93d3b6d81ca318053ac488443d2c367e5c))
* **mcp:** adopt rmcp 3.10 typed skills API (supersedes [#469](https://github.com/cedricziel/folio/issues/469)) ([#471](https://github.com/cedricziel/folio/issues/471)) ([c0c5fe6](https://github.com/cedricziel/folio/commit/c0c5fe6902988bf51371a368eafeda74fd1b7e98))
* **mcp:** serve bundled skills through the typed rmcp 3.10 skills API ([4fdbb6f](https://github.com/cedricziel/folio/commit/4fdbb6fb20842ea2633613277e93bfc8371db39d))
* **ocr:** extract scanned pages from mixed PDFs ([a910890](https://github.com/cedricziel/folio/commit/a910890a1ee9155eae589b419a84cb14855ef828))
* **ocr:** extract scanned pages from mixed PDFs ([#525](https://github.com/cedricziel/folio/issues/525)) ([f05cc84](https://github.com/cedricziel/folio/commit/f05cc843c5a5f45605d6b4fb333726e3f60c88f4)), closes [#161](https://github.com/cedricziel/folio/issues/161)
* **previews:** hide legacy results with detached revision history ([410736e](https://github.com/cedricziel/folio/commit/410736e075210a51eef824cae1453de1b2ed7c51))
* **previews:** serve artifacts for the current revision ([6fe2c49](https://github.com/cedricziel/folio/commit/6fe2c49b4c77fc40ebbf1174d41bf01f3e0d7d8b))
* **previews:** serve artifacts for the current revision ([#530](https://github.com/cedricziel/folio/issues/530)) ([1f6d816](https://github.com/cedricziel/folio/commit/1f6d816535c707979a7045042b9243bbfd5989d2))
* **processing:** bind upload jobs to the first revision ([a65167d](https://github.com/cedricziel/folio/commit/a65167de091be67091aa3a0f98e0ef1402158489))
* **processing:** bind upload jobs to the first revision ([#574](https://github.com/cedricziel/folio/issues/574)) ([5f2777a](https://github.com/cedricziel/folio/commit/5f2777a764852a8c947882fc6b97ffb61c106a43))
* **processing:** decode stage reasons in generated clients ([932f21c](https://github.com/cedricziel/folio/commit/932f21c4bfc22e9ebc20310a948cfd7e9b9c6dcd))
* **processing:** enqueue re-embedding for locked current text ([18f3f51](https://github.com/cedricziel/folio/commit/18f3f51ac5cd62ec81f6bbbba136ec9fb0185a80))
* **processing:** enqueue re-embedding for locked current text ([#559](https://github.com/cedricziel/folio/issues/559)) ([3d012c8](https://github.com/cedricziel/folio/commit/3d012c8bb711bf8dc633f2f0618eaa41abf15a17))
* **processing:** fence stage outcomes by revision identity ([577ce61](https://github.com/cedricziel/folio/commit/577ce6195276b0eca3657c5be9ed9746b9b8f165))
* **processing:** fence stage outcomes by revision identity ([#534](https://github.com/cedricziel/folio/issues/534)) ([b863b23](https://github.com/cedricziel/folio/commit/b863b238df48ece98c4a7854e34d917e27930b2a))
* **processing:** guard empty embedding repair against stale reads ([8de513f](https://github.com/cedricziel/folio/commit/8de513fdd7f66534defa5eecfbee73cc4b7337ea))
* **processing:** guard empty embedding repair against stale reads ([#546](https://github.com/cedricziel/folio/issues/546)) ([dbaf046](https://github.com/cedricziel/folio/commit/dbaf04638c94b9fca0f9e1416ceb7f95f7abf9fc))
* **processing:** hand off file artifacts when documents move ([b26808d](https://github.com/cedricziel/folio/commit/b26808de4b5427d3737e9d0090a38e5ced070bcb))
* **processing:** hand off file artifacts when documents move ([#567](https://github.com/cedricziel/folio/issues/567)) ([2bf0164](https://github.com/cedricziel/folio/commit/2bf0164ea0e5fbc2f516916a41428eb16b4a6900))
* **processing:** recheck orphan work before enqueueing ([#557](https://github.com/cedricziel/folio/issues/557)) ([a0a15c0](https://github.com/cedricziel/folio/commit/a0a15c03fc3bd2037167b8b55cded9e6555aab92))
* **processing:** recheck orphan work under the document lock ([1f53e95](https://github.com/cedricziel/folio/commit/1f53e95310d3b82603d469ed2df78488cdc9d513))
* **processing:** reject legacy work with detached revision history ([db5a7f1](https://github.com/cedricziel/folio/commit/db5a7f1d6536fbe41038dfb0df345f3362b9a498))
* **processing:** satisfy clippy in derived transactions ([d7769c9](https://github.com/cedricziel/folio/commit/d7769c990414a0a7b470b9cb2a6922bbf3a9ddac))
* **queue:** fail and skip job rows the Postgres adapter cannot read ([b9bece8](https://github.com/cedricziel/folio/commit/b9bece888ac24c6e4523d924041284d47aab09e8))
* **queue:** fail and skip job rows the SQLite adapter cannot read ([a4d69d1](https://github.com/cedricziel/folio/commit/a4d69d18be727c5049671361e984566b76637d4c))
* **queue:** fail and skip job rows the worker cannot read ([#490](https://github.com/cedricziel/folio/issues/490)) ([7b912bc](https://github.com/cedricziel/folio/commit/7b912bc62b5963484c6c4cc88b70c3bed48700b9))
* **queue:** keep stored job errors short, bound quarantining, skip bad rows in listings ([34616a1](https://github.com/cedricziel/folio/commit/34616a19b9aa39349f6d5316b147045baca60ef1))
* **queue:** reject inconsistent document embedding batches ([6476e76](https://github.com/cedricziel/folio/commit/6476e7607c5ab1792645f528635db68340263349))
* **queue:** reject inconsistent document embedding batches ([#505](https://github.com/cedricziel/folio/issues/505)) ([eef5cae](https://github.com/cedricziel/folio/commit/eef5caea9ffd6b3d8477ce63c40f8cafb0790081)), closes [#162](https://github.com/cedricziel/folio/issues/162)
* **queue:** retain claimed job origin during recovery ([5439715](https://github.com/cedricziel/folio/commit/5439715be26154570f9204ee8c184cd0d8d893d2))
* **search:** apply metadata filters before semantic candidate limits ([5c86b90](https://github.com/cedricziel/folio/commit/5c86b90ece9a04908631557e022f4470a9c88e75))
* **search:** apply metadata filters before semantic candidate limits ([#514](https://github.com/cedricziel/folio/issues/514)) ([7fe602b](https://github.com/cedricziel/folio/commit/7fe602b253f0b4b218464e69e326c8975b092f1d))
* **search:** scope indexed chunks to the current file revision ([df6c15a](https://github.com/cedricziel/folio/commit/df6c15a7b7f0ded8a61f2d78bd9e5241c070d9be))
* **search:** scope indexed chunks to the current file revision ([#537](https://github.com/cedricziel/folio/issues/537)) ([b80c8ad](https://github.com/cedricziel/folio/commit/b80c8ade48d2b42536dd0cfcf122db91ccf5d4b9))
* **search:** scope metadata in aliased document queries ([9c3acdc](https://github.com/cedricziel/folio/commit/9c3acdc56f7e5d308b7509ffcd3ab4b70def7f10))
* **security:** accept proxied same-origin posts and document auth-off behaviour ([7240ff2](https://github.com/cedricziel/folio/commit/7240ff25130e8113d50f31d8e491526f03fd5e54))
* **security:** close cross-origin access when auth is off ([#481](https://github.com/cedricziel/folio/issues/481)) ([7c9c00e](https://github.com/cedricziel/folio/commit/7c9c00e157d132a675c74b00e12a224a3a9ecc2e))
* **security:** keep the setup token out of tracing ([464d67b](https://github.com/cedricziel/folio/commit/464d67b7a483d77e5486ff150050bb2563949c0c))
* **security:** keep the setup token out of tracing ([#485](https://github.com/cedricziel/folio/issues/485)) ([9ad6989](https://github.com/cedricziel/folio/commit/9ad69893da959518b0769b95c3ba2bccfb217b58))
* **security:** reject cross-site state-changing requests when auth is off ([9b1a483](https://github.com/cedricziel/folio/commit/9b1a48374381c7208ac5199a34c47d9babcfd326))
* **security:** skip the setup link when local login is off ([5a6c3a4](https://github.com/cedricziel/folio/commit/5a6c3a4695674d4342d464124a74c3769df74600))
* **security:** stop answering cross-origin browser requests with CORS headers ([5eb2e8c](https://github.com/cedricziel/folio/commit/5eb2e8ce560a94079cf8cbd469c7ed198c67925b))
* **server:** close event streams during shutdown ([9635e1b](https://github.com/cedricziel/folio/commit/9635e1bfa2b596b13c08fe2ef64093effa8f4f2e))
* **server:** close event streams during shutdown ([#508](https://github.com/cedricziel/folio/issues/508)) ([87e1100](https://github.com/cedricziel/folio/commit/87e110000740440a6d2fc9c6b7858fdd4b970264))
* **sources:** retain outcome history after source removal ([2cccd3c](https://github.com/cedricziel/folio/commit/2cccd3c36e69d557b2d7ae6bdd89c177f4af29ad))
* **sources:** show retained lifecycle attribution ([beb167e](https://github.com/cedricziel/folio/commit/beb167eeb01ab07c43b8876f76ec4248b74615ef))
* **sources:** wrap retained outcome explanations on mobile ([56394d3](https://github.com/cedricziel/folio/commit/56394d320897e17e11a3ecf1c23baeadec241257))
* **test:** update archival worker repository adapter ([ee8fa19](https://github.com/cedricziel/folio/commit/ee8fa1914c7d69fbc48b0dc8f184d9d8aab02a12))
* **thumbnail:** bound pdfinfo, pdftoppm and convert runs with the shared timeout ([c193cb1](https://github.com/cedricziel/folio/commit/c193cb18f905346b851cad1ffdc7c60f1cf30cae))
* **vaults:** retain lifecycle facts in owner history ([ae4b261](https://github.com/cedricziel/folio/commit/ae4b26131e0aaa82b1ba665fd51fe5000f11ef04))
* **vaults:** retain lifecycle facts in owner history ([#503](https://github.com/cedricziel/folio/issues/503)) ([6c8ecd8](https://github.com/cedricziel/folio/commit/6c8ecd8c8c8750fd693be5690cb9bafeda54f50f))
* **web:** keep saved-view list titles readable ([a322ab0](https://github.com/cedricziel/folio/commit/a322ab0cd2310dc52c42ecf9073e0abc07cbc7e9))
* **web:** keep the selected vault on pages outside the vault path ([17819ea](https://github.com/cedricziel/folio/commit/17819eaa3d4acc907c783b8ff897a782a6209103))
* **web:** keep the selected vault when leaving vault-scoped pages ([#479](https://github.com/cedricziel/folio/issues/479)) ([42803be](https://github.com/cedricziel/folio/commit/42803bea117e3e82b6232dd46d7a621c2b8ee745))
* **web:** keep the way back through edits, live rows and new tabs ([6a90d15](https://github.com/cedricziel/folio/commit/6a90d1575abf8cc02c8de5a9e038b9e1f5b5199b))
* **web:** omit inspector spacing for an empty custom fields frame ([5d0c0bc](https://github.com/cedricziel/folio/commit/5d0c0bc4c8fcbecaa575eb487d28d15d5728082a))
* **web:** preserve return links through live list refreshes ([82a0881](https://github.com/cedricziel/folio/commit/82a0881e94676970451f1c04096e3645857b433a))
* **web:** reconcile live documents with the active view ([7337b27](https://github.com/cedricziel/folio/commit/7337b274eb809c39967a71de718a660a6c43e15a))
* **web:** reconcile live documents with the active view ([#506](https://github.com/cedricziel/folio/issues/506)) ([1c680e0](https://github.com/cedricziel/folio/commit/1c680e08ab1a26510385f030ff84a928d6acc3d6)), closes [#125](https://github.com/cedricziel/folio/issues/125)
* **web:** remember the vault only on page navigations ([ba10bfb](https://github.com/cedricziel/folio/commit/ba10bfbf2e136cd9d395ea93a9ce2915abab2a3d))
* **web:** restore list history only from the Folio origin ([3e9c6ab](https://github.com/cedricziel/folio/commit/3e9c6ab0de7b0f28cdeaf8711fe2df5d7957e2b4))
* **web:** retain the option page after field form submission ([4731b64](https://github.com/cedricziel/folio/commit/4731b6436b0dc5c96f706d1f6b330e2ddf870cd3))
* **web:** return from a document to the list it was opened from ([512376d](https://github.com/cedricziel/folio/commit/512376dd0f7b92df28e747c2fd84792c90bb3abb))
* **web:** return from a document to the list it was opened from ([#487](https://github.com/cedricziel/folio/issues/487)) ([0d9c3ed](https://github.com/cedricziel/folio/commit/0d9c3edebf61a3900aa7e729098d00342736ca42))
* **workflows:** fence pending runs by definition revision ([f75d7c2](https://github.com/cedricziel/folio/commit/f75d7c2d48d78ce460e0f0a88e72667c529d584d))
* **workflows:** fence pending runs by definition revision ([#553](https://github.com/cedricziel/folio/issues/553)) ([b414f16](https://github.com/cedricziel/folio/commit/b414f161d9820dfd550dddc0167e57b479ecf8c7))
* **workflows:** keep mobile attribution above row actions ([640ac2f](https://github.com/cedricziel/folio/commit/640ac2f64db65f336ad88b7673d582210e145cda))
* **workflows:** redact receiver text and show run progress ([9190639](https://github.com/cedricziel/folio/commit/91906399d4ee90b9ca8fbeaa4b522263ef2fee3d))
* **workflows:** redact receiver text and show run progress ([#584](https://github.com/cedricziel/folio/issues/584)) ([163bac0](https://github.com/cedricziel/folio/commit/163bac05d64f726292ea527b286a8b29a4114fdb))
* **workflows:** resolve domain and legacy trigger candidates ([7852cca](https://github.com/cedricziel/folio/commit/7852cca2130fc82dafc19e73f1ba2d845be25405))
* **workflows:** resolve domain and legacy trigger candidates ([#529](https://github.com/cedricziel/folio/issues/529)) ([be5e680](https://github.com/cedricziel/folio/commit/be5e680342090e68b960f764b52b7255fbacd3fa))
* **workflows:** show retained lifecycle attribution ([1d3016a](https://github.com/cedricziel/folio/commit/1d3016affd77a22dcd735520d55d5addb7fad536))

## [0.17.0](https://github.com/cedricziel/folio/compare/v0.16.0...v0.17.0) (2026-11-09)


### Features

* **apple:** report Upload intent progress and run it long on OS 27 ([#452](https://github.com/cedricziel/folio/issues/452)) ([757f726](https://github.com/cedricziel/folio/commit/757f7261355412143abcddc3ab69a1907f12dc89))


### Performance Improvements

* **api:** find shared vaults in one query and list document IDs without rows ([#456](https://github.com/cedricziel/folio/issues/456)) ([1396f3b](https://github.com/cedricziel/folio/commit/1396f3b53e96476d025150af04c0c16a3ff5e7a3))

## [0.16.0](https://github.com/cedricziel/folio/compare/v0.15.0...v0.16.0) (2026-11-09)


### Features

* **api:** report whether each listed vault is shared ([#435](https://github.com/cedricziel/folio/issues/435)) ([ee028b7](https://github.com/cedricziel/folio/commit/ee028b7155c40aa3804866a50227edcda04f033c))


### Bug Fixes

* **apple:** follow-ups for continued in-app uploads ([#445](https://github.com/cedricziel/folio/issues/445)) ([6f5e819](https://github.com/cedricziel/folio/commit/6f5e819d2778fa266f74dca52985fff97fda2fa9))
* **apple:** keep every refusal's code; tidy an attribute ([#447](https://github.com/cedricziel/folio/issues/447)) ([0519067](https://github.com/cedricziel/folio/commit/051906756c1395af017db04c1bd56916f5463f78))
* **apple:** lighter, more forgiving tag changes and pickers ([#446](https://github.com/cedricziel/folio/issues/446)) ([32ce0e0](https://github.com/cedricziel/folio/commit/32ce0e008ca2e8206755512674f5aea04166b812))
* **apple:** match widget links in any case and finish background refreshes ([866c0bf](https://github.com/cedricziel/folio/commit/866c0bf64adf26eafd59a64fc268ab37a0be88ba)), closes [#360](https://github.com/cedricziel/folio/issues/360)
* **apple:** serialize the scan telemetry test and cancel only the expiring refresh ([62952a0](https://github.com/cedricziel/folio/commit/62952a0b54209fdb295a7152b24e3b2d1a6f20e1)), closes [#360](https://github.com/cedricziel/folio/issues/360)
* **apple:** sweep leftover transfer downloads off the session update ([#448](https://github.com/cedricziel/folio/issues/448)) ([05c29bc](https://github.com/cedricziel/folio/commit/05c29bcf476fc4c008827516c2c68b78c336d0ef))
* **deps:** bump yanked spin 0.9.8 to 0.9.9 ([810df92](https://github.com/cedricziel/folio/commit/810df9202357162d7fd3556894d95eab80665598))
* **deps:** bump yanked spin 0.9.8 to 0.9.9 ([#449](https://github.com/cedricziel/folio/issues/449)) ([07bd5f9](https://github.com/cedricziel/folio/commit/07bd5f99592090f7a5bf8ebcf22c1ef93839ab22))
* **oauth:** keep a rotating client from starving a SQLite replay revoke ([86afc5f](https://github.com/cedricziel/folio/commit/86afc5fbb93d58376fc8927d06a6089b79b68272))
* **oauth:** keep a rotating client from starving a SQLite replay revoke ([#460](https://github.com/cedricziel/folio/issues/460)) ([926c9e8](https://github.com/cedricziel/folio/commit/926c9e88573901a77def630e1a0cbec12c836a6c))
* **oauth:** retry the client lookup when SQLite is locked ([15d9027](https://github.com/cedricziel/folio/commit/15d9027b24d0a9c022dadef4e91e1bd851b79739))
* **oauth:** retry the replay revoke when its SQLite commit is busy ([22d3c20](https://github.com/cedricziel/folio/commit/22d3c20f6ff86cd19eecfb87a243e1b61bae9560))
* **oauth:** retry the replay revoke when its SQLite commit is busy ([#462](https://github.com/cedricziel/folio/issues/462)) ([84facc0](https://github.com/cedricziel/folio/commit/84facc0fbd0a241ebeb23f39fb66f31d80597e50))
* **oauth:** retry the SQLite write lock and require the replay to be rejected ([5bd71a4](https://github.com/cedricziel/folio/commit/5bd71a455930762147b8f8eab99c1e7e4cb81445))
* **web:** limit PDF page navigation to the pages that have previews ([0d2a00d](https://github.com/cedricziel/folio/commit/0d2a00d316f399710634e34654ebb0a34ed9f946)), closes [#172](https://github.com/cedricziel/folio/issues/172)
* **web:** limit PDF page navigation to the pages that have previews ([#454](https://github.com/cedricziel/folio/issues/454)) ([2df5d22](https://github.com/cedricziel/folio/commit/2df5d2228d1eedfe89bc742953f6b10c39701256))
* **web:** refresh an open document's details as processing ends ([291318c](https://github.com/cedricziel/folio/commit/291318c14fb26c66b2203a3f6d46f85984b6428a)), closes [#126](https://github.com/cedricziel/folio/issues/126)
* **web:** refresh an open document's details as processing ends ([#455](https://github.com/cedricziel/folio/issues/455)) ([850d731](https://github.com/cedricziel/folio/commit/850d7312cef06318ad99f5d49ccf8fb07b1c313b))


### Performance Improvements

* **web:** coalesce queued processing refreshes per document ([e284983](https://github.com/cedricziel/folio/commit/e2849837f5edd438b47b358c60adf5475956755b))
* **web:** coalesce queued processing refreshes per document ([#457](https://github.com/cedricziel/folio/issues/457)) ([0c0515e](https://github.com/cedricziel/folio/commit/0c0515e73a91b2883362d5e39bb0bd297458c47c))

## [0.15.0](https://github.com/cedricziel/folio/compare/v0.14.0...v0.15.0) (2026-11-09)


### Features

* **apple:** continue in-app upload batches with system progress on iOS 26 ([#426](https://github.com/cedricziel/folio/issues/426)) ([4b61505](https://github.com/cedricziel/folio/commit/4b61505e230e0e99d61f17f2c1664d53b5d3593d))
* **apple:** Handoff across devices with web fallback ([#399](https://github.com/cedricziel/folio/issues/399)) ([96d6e81](https://github.com/cedricziel/folio/commit/96d6e819f459e8da0e661c6dcd5524d8df6a9d13))
* **apple:** vault-aware, undoable and bulk tag intents ([#436](https://github.com/cedricziel/folio/issues/436)) ([8ea7f21](https://github.com/cedricziel/folio/commit/8ea7f218fe56e7261d351278ab5a5742c12b36ce))


### Bug Fixes

* **apple:** prune claims on the store's clock; bound held task answers ([#439](https://github.com/cedricziel/folio/issues/439)) ([cb0fa69](https://github.com/cedricziel/folio/commit/cb0fa69fef7b2507397757e931870550c219195e))
* **apple:** sweep transfer downloads left by an earlier launch ([#433](https://github.com/cedricziel/folio/issues/433)) ([ea491b0](https://github.com/cedricziel/folio/commit/ea491b0ef7e14c93b445a5a9f4b6c818ac73b3e7))
* **ci:** kill a test process that ignores TERM after its parent exits ([88d2c26](https://github.com/cedricziel/folio/commit/88d2c26f1486898f21832b012db16e5d12aba6c0)), closes [#412](https://github.com/cedricziel/folio/issues/412)
* **ci:** stop the whole test process tree when the watchdog fires ([96fa0af](https://github.com/cedricziel/folio/commit/96fa0af83e2d821be86641ed9a5bb38d5b1bcb36)), closes [#412](https://github.com/cedricziel/folio/issues/412)
* **deps:** bump crossbeam-epoch 0.9.18 to 0.9.20 (RUSTSEC-2026-0204) ([#440](https://github.com/cedricziel/folio/issues/440)) ([b25739a](https://github.com/cedricziel/folio/commit/b25739abfe1e1c3f83aba805d47ca3b756a018d3))
* **deps:** bump rand 0.9.2 to 0.9.3 (RUSTSEC-2026-0097) ([c1f9b1f](https://github.com/cedricziel/folio/commit/c1f9b1fb1c6c77a47f7096da84bf5e40394e7cf1))
* **deps:** bump rand 0.9.2 to 0.9.3 (RUSTSEC-2026-0097) ([#441](https://github.com/cedricziel/folio/issues/441)) ([b6457cc](https://github.com/cedricziel/folio/commit/b6457cc2b1d05ca4778d9636cad87f4858beb88f))

## [0.14.0](https://github.com/cedricziel/folio/compare/v0.13.0...v0.14.0) (2026-11-08)


### Features

* **apple:** index listed documents and link Spotlight results to entities ([#396](https://github.com/cedricziel/folio/issues/396)) ([9e6bb94](https://github.com/cedricziel/folio/commit/9e6bb943674df10cbb360ddad7126fa65057b60f))
* **apple:** push notifications for processing and review ([#417](https://github.com/cedricziel/folio/issues/417)) ([76161b0](https://github.com/cedricziel/folio/commit/76161b0fd9e5c681aae4c1226a8f38e36814203c))


### Bug Fixes

* **apple:** confirm the batch lock before every request ([46d83c4](https://github.com/cedricziel/folio/commit/46d83c4dd6dccd2c37159f19037031a27943f98d)), closes [#412](https://github.com/cedricziel/folio/issues/412)
* **apple:** generation leases, wait on in-progress uploads, permanent key reuse ([72858b6](https://github.com/cedricziel/folio/commit/72858b6f35fbe4e1be801f7629c4ed7394f89d08)), closes [#412](https://github.com/cedricziel/folio/issues/412)
* **apple:** generation leases, wait on in-progress uploads, permanent key reuse ([#429](https://github.com/cedricziel/folio/issues/429)) ([fd2845d](https://github.com/cedricziel/folio/commit/fd2845d039ac4aca45e6e0c7ff138f5b661c368c))
* **apple:** keep the server message for unknown 409 codes; unnest a test require ([e2b1f51](https://github.com/cedricziel/folio/commit/e2b1f51a1a3aeeb71f7a2916aa3fc64994a6f806)), closes [#412](https://github.com/cedricziel/folio/issues/412)
* **apple:** record extension telemetry from the first request and flush intents ([#400](https://github.com/cedricziel/folio/issues/400)) ([6ac21da](https://github.com/cedricziel/folio/commit/6ac21da6def91020e24a1db45de5e4794e308a13))
* harden keyed uploads and background share retries ([#425](https://github.com/cedricziel/folio/issues/425)) ([a5fcb47](https://github.com/cedricziel/folio/commit/a5fcb47d21035043ec70f97623e9975cefbaac97))
* **push:** address review on registration, sending and startup ([8f48b8c](https://github.com/cedricziel/folio/commit/8f48b8c6867bcf1b7a2a16e96ff14e596cbf6a55))
* **push:** hold leases per flush, keep collapse ids, record import outcomes ([7d14002](https://github.com/cedricziel/folio/commit/7d1400253bcb80a73318212ecc59794c58ee69df)), closes [#420](https://github.com/cedricziel/folio/issues/420)
* **push:** hold leases per flush, keep collapse ids, record import outcomes ([#437](https://github.com/cedricziel/folio/issues/437)) ([b5ef7c1](https://github.com/cedricziel/folio/commit/b5ef7c1e3141f4154981ee2a1e8d7fbe348f6c98))
* **push:** log releases lost to another sender, document holder semantics ([d164832](https://github.com/cedricziel/folio/commit/d16483261a8ba5f3f508778c0960671c61319318))

## [0.13.0](https://github.com/cedricziel/folio/compare/v0.12.0...v0.13.0) (2026-11-08)


### Features

* **apple:** float the inbox Scan button on Liquid Glass ([#408](https://github.com/cedricziel/folio/issues/408)) ([35c9aa7](https://github.com/cedricziel/folio/commit/35c9aa7d5ed5fae792bab7f64abc424db67dc50d))
* serve apple-app-site-association for self-built apps ([#403](https://github.com/cedricziel/folio/issues/403)) ([bfe2ad1](https://github.com/cedricziel/folio/commit/bfe2ad16c02aa3652ba3f7f844310716763b18d3))


### Bug Fixes

* **apple:** keep the File Provider cache across token refreshes ([9054b86](https://github.com/cedricziel/folio/commit/9054b86743d83316dc89d8af4382a286d275daa0)), closes [#398](https://github.com/cedricziel/folio/issues/398)
* **apple:** keep the File Provider cache across token refreshes ([#421](https://github.com/cedricziel/folio/issues/421)) ([f818092](https://github.com/cedricziel/folio/commit/f818092cbbe6e68d9caa518cdc89d31c51174398))
* **apple:** retry unfinished share and Shortcut steps without duplicates ([#383](https://github.com/cedricziel/folio/issues/383)) ([296405c](https://github.com/cedricziel/folio/commit/296405c45422df2253eaf96ffac31b4b6e9b8d9a))
* **apple:** scope the File Provider catalog cache to the sign-in and refresh vaults on enumeration ([#402](https://github.com/cedricziel/folio/issues/402)) ([e48323e](https://github.com/cedricziel/folio/commit/e48323e642e26085341af2d39913b110ebfeef7e))
* **auth:** serialize RFC 7009 revocation with token exchanges ([#415](https://github.com/cedricziel/folio/issues/415)) ([70d53f6](https://github.com/cedricziel/folio/commit/70d53f6e01d0aca117c473e0342ed52bd6b51b7b))


### Performance Improvements

* **apple:** render scan PDFs off the main actor ([bddceb9](https://github.com/cedricziel/folio/commit/bddceb945f882080a8304e00a1178f809a0b7b7c)), closes [#201](https://github.com/cedricziel/folio/issues/201)
* **apple:** render scan PDFs off the main actor ([#419](https://github.com/cedricziel/folio/issues/419)) ([9909f9f](https://github.com/cedricziel/folio/commit/9909f9f6453de619fec34df924539975063624b8))

## [0.12.0](https://github.com/cedricziel/folio/compare/v0.11.1...v0.12.0) (2026-11-08)


### Features

* **api:** record browse scope on list spans and link page loads to their trace ([0f2f781](https://github.com/cedricziel/folio/commit/0f2f781830763ab792a5ef634ee485e139baa1f0))
* **apple:** classify documents from the detail view ([832e923](https://github.com/cedricziel/folio/commit/832e923032463d0f018cfbdb932913f69d40a72d)), closes [#135](https://github.com/cedricziel/folio/issues/135)
* **apple:** classify documents from the detail view ([#391](https://github.com/cedricziel/folio/issues/391)) ([de9c3f9](https://github.com/cedricziel/folio/commit/de9c3f9e2ea8e5d8fc34fc165eeac21e7d540dbe))
* **web:** client sessions, screen and action telemetry ([#386](https://github.com/cedricziel/folio/issues/386)) ([19355a0](https://github.com/cedricziel/folio/commit/19355a02e2e86a613f3de03909cb22652dcbe12e))
* **web:** export session, screen and action events ([ba7d7bc](https://github.com/cedricziel/folio/commit/ba7d7bcde71d70718913930a69b048eacd64fd38))
* **web:** session store and UI event vocabulary for telemetry ([ee0b8da](https://github.com/cedricziel/folio/commit/ee0b8dacac07c6d1412209b5d6801c1c83940d28))


### Bug Fixes

* **api:** count only ID taxonomy filters, scope palette search and time error pages ([777a6fa](https://github.com/cedricziel/folio/commit/777a6face6b77b468d8decb4b6ddc1afb03c7257))
* **apple:** bound the share flush, retry telemetry after outages, refresh after uploads ([5fd6601](https://github.com/cedricziel/folio/commit/5fd660168e64981d9c496912295e9c332181c6d8))
* **apple:** coalesce extension flushes and close cache and server races ([4ccdb94](https://github.com/cedricziel/folio/commit/4ccdb94e19d50463e972da355bfd3bc349a87af6))
* **apple:** follow server review rules and keep saves through reloads ([c577a26](https://github.com/cedricziel/folio/commit/c577a2601d139f84d97c1a75c3364c3356f78bf4))
* **apple:** keep refreshed document details consistent under races ([5fa4e87](https://github.com/cedricziel/folio/commit/5fa4e87a35bcf697202d46bb913a215bc84705bb))
* **apple:** load Files folders without per-item list downloads; keep extension telemetry ([#377](https://github.com/cedricziel/folio/issues/377)) ([0ced603](https://github.com/cedricziel/folio/commit/0ced603a7dfec7328e56e71ccf549ad2ea287d70))
* **apple:** refresh the selected document's details when list data changes ([#379](https://github.com/cedricziel/folio/issues/379)) ([c29c2b6](https://github.com/cedricziel/folio/commit/c29c2b61742a3a8233fd1ce440d950a550f133f0))
* **apple:** remove Spotlight entries after deletion and sign-out ([#380](https://github.com/cedricziel/folio/issues/380)) ([4bd0656](https://github.com/cedricziel/folio/commit/4bd065643b89eef74add835a7646eacfe89e8410))
* **apple:** resolve the flush plan without a circular reference ([391541e](https://github.com/cedricziel/folio/commit/391541e5e1ef4e03e54ea59881401a19cf7bb6b4))
* **apple:** scope Spotlight entries to the account and drop stale ones ([62a6d55](https://github.com/cedricziel/folio/commit/62a6d55d13e77f5cf13009287a5aa2e4b5e0cca9))
* **auth:** revoke replayed refresh grants under the client lock ([9330b84](https://github.com/cedricziel/folio/commit/9330b84645e4c31a1b282784765933abd83a1aed))
* **auth:** revoke replayed refresh grants under the client lock ([#414](https://github.com/cedricziel/folio/issues/414)) ([69b1769](https://github.com/cedricziel/folio/commit/69b1769845673f95f2b34e3e97cea4494c023704))
* **auth:** serialize token issuance with client disconnect ([6f7fab9](https://github.com/cedricziel/folio/commit/6f7fab9b2b88583a19f3f72c732328b16ea77b09)), closes [#306](https://github.com/cedricziel/folio/issues/306)
* **auth:** serialize token issuance with client disconnect ([#409](https://github.com/cedricziel/folio/issues/409)) ([f2ad4d9](https://github.com/cedricziel/folio/commit/f2ad4d947ea1210ba2c9bd4938dee775065fceb3))
* **server:** continue request traces into queued jobs ([feac1fa](https://github.com/cedricziel/folio/commit/feac1faa238c353aef92803e7ca08dee73c687c0))
* **server:** continue request traces into queued jobs ([#390](https://github.com/cedricziel/folio/issues/390)) ([5d10916](https://github.com/cedricziel/folio/commit/5d109163a9c0f4bcd22c48d9d179c4116b4c23eb))
* **server:** keep job traces bounded and parented by the caller ([c718908](https://github.com/cedricziel/folio/commit/c7189089c7a6721496abdf5c27252ba983705aae))
* **web:** keep sessions when storage refuses writes and spare the relay budget ([797cb2e](https://github.com/cedricziel/folio/commit/797cb2eb998b876be3ed2f087fdadf5cf8b8f506))

## [0.11.1](https://github.com/cedricziel/folio/compare/v0.11.0...v0.11.1) (2026-11-08)


### Bug Fixes

* **apple:** drop earlier results when a load for a new search fails ([c60ba7b](https://github.com/cedricziel/folio/commit/c60ba7b1b530f68fa5bd95c76cb7d07ec0107d55))
* **apple:** iPad document list loading, errors and add actions ([#374](https://github.com/cedricziel/folio/issues/374)) ([b0093dd](https://github.com/cedricziel/folio/commit/b0093dd3a2c61d057e02fa90dab2bd981b1c3462))
* **apple:** keep documents visible when a refresh fails; move Add actions to the iPad toolbar ([fefdd43](https://github.com/cedricziel/folio/commit/fefdd431e84751cc9de7b4f562319487c7b40850))
* **apple:** show list reload indicator above the documents ([8d8c4f1](https://github.com/cedricziel/folio/commit/8d8c4f1667a777ef42c656e49d643541817a907e))
* **infra:** stop recording settings values as span attributes ([c662280](https://github.com/cedricziel/folio/commit/c662280912ed072921798a737ef28967c41334e9))
* **infra:** stop recording settings values as span attributes ([#382](https://github.com/cedricziel/folio/issues/382)) ([2b8b70e](https://github.com/cedricziel/folio/commit/2b8b70ea0ea15b2d261172a92622929add98d813))

## [0.11.0](https://github.com/cedricziel/folio/compare/v0.10.0...v0.11.0) (2026-11-08)


### Features

* **apple:** date documents in Files and Finder by the date on the document ([3a1534c](https://github.com/cedricziel/folio/commit/3a1534cfab65c70dd5a1e93448b7efbf64108b39))
* **apple:** date documents in Files and Finder by the date on the document ([#349](https://github.com/cedricziel/folio/issues/349)) ([aedb902](https://github.com/cedricziel/folio/commit/aedb9029e261734cbf8e8a76efd5cbbc7414fd13))
* **apple:** keep Recents, Finder tags and favorites on Folio files ([ecbb388](https://github.com/cedricziel/folio/commit/ecbb3886d3679349e5f1904b62be4c00f82fe2df))
* **apple:** keep Recents, Finder tags, favorites and Keep Downloaded on Folio files ([#347](https://github.com/cedricziel/folio/issues/347)) ([e143bce](https://github.com/cedricziel/folio/commit/e143bce8cc5c00c52da1988b287c5b348de31f8b))
* **apple:** offer Keep Downloaded for Folio files and folders on macOS ([d191af3](https://github.com/cedricziel/folio/commit/d191af3425ac0b62c598cd6427c914f2de39d2b3))
* record document file sizes and show them in Files and Finder ([2b6665e](https://github.com/cedricziel/folio/commit/2b6665e61e8489f42563655d5acab9f6a941359b))
* record document file sizes and show them in Files and Finder ([#348](https://github.com/cedricziel/folio/issues/348)) ([7979fcb](https://github.com/cedricziel/folio/commit/7979fcb53e6d94bf2f227a60976b91bd87671d9c))


### Bug Fixes

* **apple:** don't fail an upload over its local metadata ([eff1154](https://github.com/cedricziel/folio/commit/eff11544baf8eb8772c52e039993f7afdbadc6f8))
* **apple:** give File Provider folders real dates instead of 1970 ([6c72494](https://github.com/cedricziel/folio/commit/6c7249461cee4ea1f85d44e4b4bda22681f858c0))
* **apple:** keep favorite ranks to iOS, where the API exists ([d1ed212](https://github.com/cedricziel/folio/commit/d1ed212e8eeccfede3bc072718d20c39eb86771f))
* **apple:** keep local metadata through uploads and overlapping instances ([50bf455](https://github.com/cedricziel/folio/commit/50bf455871f116ca720e2d2fb18b2d747c9228cc))
* **apple:** real folder dates and a refreshing Files tree ([#345](https://github.com/cedricziel/folio/issues/345)) ([5e86aed](https://github.com/cedricziel/folio/commit/5e86aedcdb7584f340bb5f09b8441f4f6559702d))
* **apple:** refresh the Files tree whenever the app becomes active ([ca18bdc](https://github.com/cedricziel/folio/commit/ca18bdc80b722d27300a958769b73f485fac9441))
* make the file size backfill cheap per batch and resilient ([ca70bf1](https://github.com/cedricziel/folio/commit/ca70bf1c80a433f6378d04e6d15957fe46cd739b))

## [0.10.0](https://github.com/cedricziel/folio/compare/v0.9.1...v0.10.0) (2026-11-08)


### Features

* add the Paperless source kind and its config section ([b996cc2](https://github.com/cedricziel/folio/commit/b996cc2e8769c24f06dc0d8476040cf0d366196c))
* **api:** list import as a document source kind in OpenAPI ([1ceafc6](https://github.com/cedricziel/folio/commit/1ceafc63ab7895f316a1e057edc450fd90623ed9))
* **core:** add modified_since and CompleteIdSet to PaperlessReader ([d3b5b1c](https://github.com/cedricziel/folio/commit/d3b5b1c6be312d29390b935d91e98768f6cdd203))
* **core:** add Paperless import run, item and ledger storage ([0dfc4be](https://github.com/cedricziel/folio/commit/0dfc4be734eaaf468cc84daf92870bc81fb6f147))
* **core:** add the PaperlessReader port ([29aa8cd](https://github.com/cedricziel/folio/commit/29aa8cd0869c944950ba9c447d52832f788ffb8c))
* **core:** build Paperless import item payloads ([b91c5e9](https://github.com/cedricziel/folio/commit/b91c5e93d7754217da83267646a2fdf5b8853b47))
* **core:** detect Paperless custom-field kind conflicts ([6983f27](https://github.com/cedricziel/folio/commit/6983f2760b4a4beba17dd28e4a851704e44dbb6b))
* **core:** fingerprint Paperless documents and diff them against the ledger ([827c4b1](https://github.com/cedricziel/folio/commit/827c4b1e6500b421c073abf3f0778ff25cb1b6ca))
* **core:** Paperless import planning logic ([#338](https://github.com/cedricziel/folio/issues/338)) ([131f5a9](https://github.com/cedricziel/folio/commit/131f5a972da2416ca9a8db27b12fe5084a91ae5e))
* **core:** plan Paperless taxonomy mapping with deterministic names ([e925ca4](https://github.com/cedricziel/folio/commit/e925ca4215f2d88577803af7c927c2d4bd1dd18a))
* **core:** plan Paperless trash items behind the safety threshold ([fca88de](https://github.com/cedricziel/folio/commit/fca88de5c3b99ecad3f91a173786955ca7a2c49d))
* **core:** pre-validate imported values, notes and ASN ([f91d1fb](https://github.com/cedricziel/folio/commit/f91d1fbc5827630d475515ee5ef8f919bd6f5a4f))
* **db:** add Paperless import run and sync ledger tables ([4d2e98e](https://github.com/cedricziel/folio/commit/4d2e98e4dbe71b153c62e447df84efebc7e1c332))
* **design:** add progress, table, field and filter components ([937c794](https://github.com/cedricziel/folio/commit/937c79480748819027aedc12bccad72e1bb8a167))
* **design:** add progress, table, field and filter components ([#336](https://github.com/cedricziel/folio/issues/336)) ([25dcc2d](https://github.com/cedricziel/folio/commit/25dcc2dc4569504c12b4906a89ffdc5b01307044))
* **infra:** add [import] config section for allowed roots and file size limit ([1cde079](https://github.com/cedricziel/folio/commit/1cde079e307f08ac7b0a025ab6a41e091654e7fe))
* **infra:** confine import directories to the allowed roots ([5f447de](https://github.com/cedricziel/folio/commit/5f447deed8f734b7dcb6cb21f0bc0ce35e030433))
* **infra:** create imported documents in one transaction ([e500d08](https://github.com/cedricziel/folio/commit/e500d0827d3027a0b8a4146f07eb8cc3f4142329))
* **infra:** import config section and Paperless migration guide ([#332](https://github.com/cedricziel/folio/issues/332)) ([4f2c75c](https://github.com/cedricziel/folio/commit/4f2c75cc60eb96e408977677cafa9d60f51d692a))
* **infra:** keep imports and their processing out of workflows ([03b5173](https://github.com/cedricziel/folio/commit/03b5173703b56cbb41209f571680298f3891ecb8))
* **infra:** Paperless export reader and path guards ([#331](https://github.com/cedricziel/folio/issues/331)) ([ba3c65f](https://github.com/cedricziel/folio/commit/ba3c65f749357ddef2035e3b1d911a2cdf77ed93))
* **infra:** Paperless REST reader ([#342](https://github.com/cedricziel/folio/issues/342)) ([ce3d600](https://github.com/cedricziel/folio/commit/ce3d600e68471f312961e8fa6f566f2142110c82))
* **infra:** read a Paperless library through its REST API ([07f17a4](https://github.com/cedricziel/folio/commit/07f17a4fd394ad5435735bfe21be6e60bf9c72db))
* **infra:** record external references on documents and notes ([9ad874c](https://github.com/cedricziel/folio/commit/9ad874c9277faac3e3f24aa1bd2821504e28d318))
* **infra:** refuse unsafe paths to Paperless originals ([6c405cc](https://github.com/cedricziel/folio/commit/6c405cc9747d88dad07761a65fb44802fce0ee1e))
* **infra:** stream Paperless-ngx exports through PaperlessReader ([a0ff42a](https://github.com/cedricziel/folio/commit/a0ff42a6f40e68cc36d0c9ff8c9d3eec250f00de))
* **infra:** sync incrementally from a Paperless instance ([d5a80c1](https://github.com/cedricziel/folio/commit/d5a80c145fe9d624a17a24137a882bf79b0d3f4f))
* Paperless import foundation (document refs, create_imported, Import origin) ([#335](https://github.com/cedricziel/folio/issues/335)) ([fbacd45](https://github.com/cedricziel/folio/commit/fbacd453e914f3f11be0caef15990496e7c45b01))
* Paperless import run, item and ledger storage ([#340](https://github.com/cedricziel/folio/issues/340)) ([47998db](https://github.com/cedricziel/folio/commit/47998db1fb32fda303c224ddb6a0f2c4c5f30575))
* Paperless source kind with admin-only access ([#339](https://github.com/cedricziel/folio/issues/339)) ([c54557f](https://github.com/cedricziel/folio/commit/c54557f3b5e800184018302c2e86a3740d1415dd))
* resolve callers' instance permissions through a port ([f82500d](https://github.com/cedricziel/folio/commit/f82500d92f9ae61544017bca755a26da64bbcc01))
* restrict Paperless sources to admins who own the vault ([f78f690](https://github.com/cedricziel/folio/commit/f78f69083c732b04a4099210e7b733cc299c21e6))
* **ui:** add the Paperless variant of the source form ([69c9991](https://github.com/cedricziel/folio/commit/69c99911a009d58e4433e1210764732391f149dd))


### Bug Fixes

* **api:** harden the Paperless source routes ([c3e92af](https://github.com/cedricziel/folio/commit/c3e92afe7292f862fde7257794764702b647be7a))
* **api:** require the email password again when its server changes ([73eef40](https://github.com/cedricziel/folio/commit/73eef406641699ea8019cc28ceecb81a196a5c04))
* **api:** require the email password again when its server changes ([#344](https://github.com/cedricziel/folio/issues/344)) ([0f66af7](https://github.com/cedricziel/folio/commit/0f66af73562feefe0dc24029ff7cb1c5ed9f6bda))
* **apple:** close a scan review only from its own completion ([#321](https://github.com/cedricziel/folio/issues/321)) ([a5d9034](https://github.com/cedricziel/folio/commit/a5d90340e29f62c6436d56b9ad68fe330a5a868b)), closes [#166](https://github.com/cedricziel/folio/issues/166)
* **core:** fingerprint Paperless documents in a fixed canonical form ([67a283f](https://github.com/cedricziel/folio/commit/67a283f65bf2c4349b43ddd5138f7ae099a3acbb))
* **core:** keep CompleteIdSet from being built empty by default ([b789e8a](https://github.com/cedricziel/folio/commit/b789e8abe661d62f8754bc14c8c3beceb35c40cc))
* **core:** keep CompleteIdSet from being built empty by default ([#334](https://github.com/cedricziel/folio/issues/334)) ([707ea45](https://github.com/cedricziel/folio/commit/707ea45a1ee4200cd5cc460acd14cad974bd85f0))
* **core:** keep distinct Paperless tags apart and skip blank names ([927f23e](https://github.com/cedricziel/folio/commit/927f23ecfe41f47e74ff29b22b1274bd2382f8c3))
* **core:** normalise Paperless URLs and bound their length ([e7e6d5a](https://github.com/cedricziel/folio/commit/e7e6d5ac253d7ed39f7cee743af9604d8fe5403a))
* **core:** reapply Paperless documents only for retryable drops ([616d1e6](https://github.com/cedricziel/folio/commit/616d1e612934ca6c5861e32b9f7aba904b2356b5))
* **core:** report Paperless field clashes and plan select options ([e079cc2](https://github.com/cedricziel/folio/commit/e079cc2bafdab4bf2f00904936a9a7809a767276))
* **core:** route every Paperless plan through the trash gate ([be3ded8](https://github.com/cedricziel/folio/commit/be3ded8dee481131945c550e43403a0120e43fb3))
* **core:** skip a managed Paperless source that config overrides ([7bc8fcf](https://github.com/cedricziel/folio/commit/7bc8fcfd273fa525627d9b3ac70840cdb9c51cf6))
* **design:** tighten focus, motion and table rules in new components ([a6b2b26](https://github.com/cedricziel/folio/commit/a6b2b26b13f5783686b02adf5964e9d28c9090a7))
* **infra:** check the Paperless slot inside the write transaction ([96b720e](https://github.com/cedricziel/folio/commit/96b720e900a7494e3ea40f990e2a6dac32166da7))
* **infra:** export unsigned span arguments as integers ([9ff8628](https://github.com/cedricziel/folio/commit/9ff8628a73af4ce87e88a23d53e1e93f93b7e206))
* **infra:** fail single Paperless documents instead of whole scans ([0cab06b](https://github.com/cedricziel/folio/commit/0cab06b3ac694366c0c68c7523be55a684bdaef3))
* **infra:** guard import run transitions and sync-state writes ([168f3b4](https://github.com/cedricziel/folio/commit/168f3b4e110fc0743f48d97ae5d325a845d70e73))
* **infra:** make the Paperless REST listing safe under concurrent edits ([cf20928](https://github.com/cedricziel/folio/commit/cf209286750dff6ae14f5ec652f71d44ce1ea52f))
* **infra:** open import directories while checking them against the roots ([ca48472](https://github.com/cedricziel/folio/commit/ca484724c477a48f5c24a3bfaf153a7876fe4854))
* **infra:** open Paperless originals without following any symlink ([a757928](https://github.com/cedricziel/folio/commit/a75792805b29f13b50280aa98c7d6542642cbced))
* **infra:** queue an import's embedding job with its document ([0c759b8](https://github.com/cedricziel/folio/commit/0c759b8bb8f791e36f29febbba6592c8b3f90038))
* **infra:** read Paperless exports through one directory handle ([d5fd804](https://github.com/cedricziel/folio/commit/d5fd8047f887dc49815aad67f82a25676776dd5a))
* **infra:** read the Paperless version from the documents endpoint ([1bba765](https://github.com/cedricziel/folio/commit/1bba765f6e871110f66022802741c71c7ef0f668))
* **infra:** refuse originals swapped between the path check and the open ([c2aefe2](https://github.com/cedricziel/folio/commit/c2aefe25ca6c328b511e3ef9c989bc1c8ff04a17))
* **telemetry:** export the HTTP status code as an integer ([d8c8a1e](https://github.com/cedricziel/folio/commit/d8c8a1e794dc50d62c7f8edeba4d89604cf80d97))
* **telemetry:** export unsigned span attributes as integers ([#328](https://github.com/cedricziel/folio/issues/328)) ([d588efa](https://github.com/cedricziel/folio/commit/d588efa5126b9c0ac1958cf12fc9f80d83aa4739))

## [0.9.1](https://github.com/cedricziel/folio/compare/v0.9.0...v0.9.1) (2026-11-07)


### Bug Fixes

* **apple:** check download status before reading the error body ([c45feeb](https://github.com/cedricziel/folio/commit/c45feeb9225eda0e32bdfec90741b901d5da6753)), closes [#156](https://github.com/cedricziel/folio/issues/156)
* **apple:** check download status before reading the error body ([#322](https://github.com/cedricziel/folio/issues/322)) ([8aac098](https://github.com/cedricziel/folio/commit/8aac0989f2d3f048296b624b4a322849e2178b90)), closes [#156](https://github.com/cedricziel/folio/issues/156)
* **apple:** check the server again before a refresh changes credentials ([8724603](https://github.com/cedricziel/folio/commit/87246034e275f87cce8f032d62ddab91c714b1bb))
* **apple:** keep credentials bound to the server that issued them ([#305](https://github.com/cedricziel/folio/issues/305)) ([e53c38b](https://github.com/cedricziel/folio/commit/e53c38bf0a0ca1716fb66cb68c5f73a66dea11a5))
* **apple:** keep File Provider sibling names unique after sanitizing ([d15a22f](https://github.com/cedricziel/folio/commit/d15a22f2e72cc6b90811a26a5343cd1383e6cc99)), closes [#174](https://github.com/cedricziel/folio/issues/174)
* **apple:** keep File Provider sibling names unique after sanitizing ([#324](https://github.com/cedricziel/folio/issues/324)) ([77208d6](https://github.com/cedricziel/folio/commit/77208d62f1bb20f98de54dc20b91b205a1e354bc)), closes [#174](https://github.com/cedricziel/folio/issues/174)
* **apple:** name failed operation spans with error.type and status ([#301](https://github.com/cedricziel/folio/issues/301)) ([02a734b](https://github.com/cedricziel/folio/commit/02a734b5b51151fc2ae8b83ca17b6a8675e7dd61)), closes [#300](https://github.com/cedricziel/folio/issues/300)
* **auth:** invalidate pending second-factor logins after a password change ([#304](https://github.com/cedricziel/folio/issues/304)) ([51f560b](https://github.com/cedricziel/folio/commit/51f560bd6b4a35f7aaa789c8672d3828dbc2067a)), closes [#164](https://github.com/cedricziel/folio/issues/164)
* **web:** ask before moving a source or workflow to the trash ([0ecb1c7](https://github.com/cedricziel/folio/commit/0ecb1c739310729d36aa989fb7ac883213d39d25))
* **web:** ask before moving a source or workflow to the trash ([#326](https://github.com/cedricziel/folio/issues/326)) ([17b2950](https://github.com/cedricziel/folio/commit/17b2950ab48812af0edd409df58279655480c850)), closes [#130](https://github.com/cedricziel/folio/issues/130)
* **web:** force OCR when reading a document again ([090afa7](https://github.com/cedricziel/folio/commit/090afa79a03032253750efda9b094192336079ac)), closes [#160](https://github.com/cedricziel/folio/issues/160)
* **web:** send the unsaved edits when testing a workflow ([acfedb5](https://github.com/cedricziel/folio/commit/acfedb55f7f6dd808f07d3bdf5f7f0030d63919a))
* **web:** send the unsaved edits when testing a workflow ([#323](https://github.com/cedricziel/folio/issues/323)) ([352c705](https://github.com/cedricziel/folio/commit/352c7054f1bb1af33d3caeb09247e04f3016b9d9)), closes [#127](https://github.com/cedricziel/folio/issues/127)
* **worker:** rerun OCR for forced processing jobs ([23c883d](https://github.com/cedricziel/folio/commit/23c883db5847ebf1ca7bd1943afb6d1b8804d26b)), closes [#160](https://github.com/cedricziel/folio/issues/160)
* **worker:** rerun OCR when reading a document again ([#325](https://github.com/cedricziel/folio/issues/325)) ([7bf3cc0](https://github.com/cedricziel/folio/commit/7bf3cc02da09a307e97bd90344708fed5697d82a)), closes [#160](https://github.com/cedricziel/folio/issues/160)

## [0.9.0](https://github.com/cedricziel/folio/compare/v0.8.0...v0.9.0) (2026-11-03)


### Features

* **api:** expose authorized document entry CRUD ([839db54](https://github.com/cedricziel/folio/commit/839db54f0da86232e6549449e3f8949aa73a476f))
* **api:** expose authorized document entry CRUD ([#283](https://github.com/cedricziel/folio/issues/283)) ([2618a1a](https://github.com/cedricziel/folio/commit/2618a1a60adef1065b76afdc61a639f713525d7c))
* **api:** expose vault-scoped saved-view management ([8415973](https://github.com/cedricziel/folio/commit/84159731325f33666919900ca622a346b3da41e8))
* **api:** expose vault-scoped saved-view management ([#278](https://github.com/cedricziel/folio/issues/278)) ([1658afd](https://github.com/cedricziel/folio/commit/1658afd3e4a25bb206f815d724017c81c35cbecd))
* **api:** list source outcomes over JSON and the web ([473bc42](https://github.com/cedricziel/folio/commit/473bc4216d0b82b381015a7211e021a840906f6b))
* **api:** set review decisions and filter by review state ([e26d96b](https://github.com/cedricziel/folio/commit/e26d96bacc909c96fa97f8ea460fe93a2589e9c5))
* **apple:** add document notes and comments ([39477b6](https://github.com/cedricziel/folio/commit/39477b602974ad1ee4bd6f570569762c6d18a743))
* **apple:** add document notes and comments ([#292](https://github.com/cedricziel/folio/issues/292)) ([35cff77](https://github.com/cedricziel/folio/commit/35cff7739ae046d0e656802ac627f9781a965564))
* **apple:** add review controls and review and date filters ([91701e7](https://github.com/cedricziel/folio/commit/91701e7df519168d5379e6a3abd78e0de105ebd6))
* **apple:** manage classifications with trash and restore ([26f5dd4](https://github.com/cedricziel/folio/commit/26f5dd4117ac9efd128581699cb73c6d9d09269d))
* **apple:** manage classifications with trash and restore ([#315](https://github.com/cedricziel/folio/issues/315)) ([bb16198](https://github.com/cedricziel/folio/commit/bb161981230d2e7b793a986b2a395ac6830e386d))
* **apple:** save and restore document views ([5f201f9](https://github.com/cedricziel/folio/commit/5f201f912674493bdccff60e2c4fba700be85c3d))
* **apple:** save and restore document views ([#297](https://github.com/cedricziel/folio/issues/297)) ([b81ca98](https://github.com/cedricziel/folio/commit/b81ca98fc29c5d39d7b8ee9dbbd6b4634a80e457))
* **apple:** show source outcomes and activity ([1f47e65](https://github.com/cedricziel/folio/commit/1f47e650870117bd033eaec09782ad4f4ce91963))
* **apple:** show source outcomes and activity ([#316](https://github.com/cedricziel/folio/issues/316)) ([1ef0a92](https://github.com/cedricziel/folio/commit/1ef0a9205aaf4fade25f678274dbad73486b81e6))
* **core:** build processing stage domain events ([b00788e](https://github.com/cedricziel/folio/commit/b00788ed70a7a66b324d931bd724ba78d2a430c4))
* **core:** capture trusted lineage in domain events ([#266](https://github.com/cedricziel/folio/issues/266)) ([b605c80](https://github.com/cedricziel/folio/commit/b605c808d684d777482e68c8b6b05cfe344fc28e))
* **core:** define document note and comment contracts ([#257](https://github.com/cedricziel/folio/issues/257)) ([b01273d](https://github.com/cedricziel/folio/commit/b01273d52410c8e9cc16659ad450177b9b2e7e45))
* **core:** define the metadata value repository port ([c16c8d8](https://github.com/cedricziel/folio/commit/c16c8d8385c49f033749b2d158da8849a9bb52d7))
* **core:** define vault-owned metadata fields and options ([#267](https://github.com/cedricziel/folio/issues/267)) ([c5d9a72](https://github.com/cedricziel/folio/commit/c5d9a72621709a4be87e243f9953b5fd67d56144))
* **core:** model processing attempt outcomes ([f010b45](https://github.com/cedricziel/folio/commit/f010b45140b2bbb87b22953f60791185b35e1434))
* **core:** model processing attempt outcomes ([#270](https://github.com/cedricziel/folio/issues/270)) ([2353a4d](https://github.com/cedricziel/folio/commit/2353a4d73fa2a0785f525259f7a5dff41b312cd4))
* **db:** add typed metadata value storage ([8ff28f4](https://github.com/cedricziel/folio/commit/8ff28f41b1bc9dae04c1d0d11ae8081ff92e5d93))
* **db:** persist typed document metadata values ([#310](https://github.com/cedricziel/folio/issues/310)) ([e107015](https://github.com/cedricziel/folio/commit/e1070156bcedb7cd28ac59921f957ee78849d269))
* **db:** persist typed metadata values atomically ([9902691](https://github.com/cedricziel/folio/commit/9902691353841891d080176b733ebc6c1f07d19c))
* **documents:** derive inbox status from explicit review decisions ([8480ce9](https://github.com/cedricziel/folio/commit/8480ce91c0689428f0d3d3af5fa5dc8cff38443b))
* **documents:** edit calendar dates in web and Apple clients ([91ee12f](https://github.com/cedricziel/folio/commit/91ee12f5efe4444088827731d8f0018eb54e48eb))
* **documents:** edit calendar dates in web and Apple clients ([#290](https://github.com/cedricziel/folio/issues/290)) ([04db943](https://github.com/cedricziel/folio/commit/04db943cac8acec817419461681f8a471b161e91))
* **documents:** filter documents by review state and document date ([9048dcf](https://github.com/cedricziel/folio/commit/9048dcf7524566d402097d4a82cad9a56fcaf9cd))
* **documents:** persist explicit review decisions ([9fceb69](https://github.com/cedricziel/folio/commit/9fceb69bb629192f3fc42e1b7e432d5af2fb99c1))
* **documents:** persist explicit review decisions ([#295](https://github.com/cedricziel/folio/issues/295)) ([af82358](https://github.com/cedricziel/folio/commit/af82358416f99c3e06d9661ffc07ae8c32734c44))
* **documents:** record document attribution history ([052b16d](https://github.com/cedricziel/folio/commit/052b16d7c17f713cf7983b3685224a96049601d9))
* **documents:** record document attribution history ([#313](https://github.com/cedricziel/folio/issues/313)) ([e5f69d4](https://github.com/cedricziel/folio/commit/e5f69d4dcd56b0412b626f6f3d56ac9a90f1e5c4))
* **documents:** review and date controls in API, web and Apple clients ([#314](https://github.com/cedricziel/folio/issues/314)) ([771326f](https://github.com/cedricziel/folio/commit/771326f1554f12160ba5f2d6ec6ea28efc0dca0e))
* **events:** bound complete metadata value snapshots ([4eca1dd](https://github.com/cedricziel/folio/commit/4eca1dd9cd57ab1e2146c0c2ed8cb1715cf670e2))
* **events:** bound complete metadata value snapshots ([#296](https://github.com/cedricziel/folio/issues/296)) ([d4cdcae](https://github.com/cedricziel/folio/commit/d4cdcaecc4d034df020af7fbc22308e020767b1a))
* **events:** build metadata envelopes with shared mutation lineage ([35a3ef2](https://github.com/cedricziel/folio/commit/35a3ef2d2fca0d028fb9049d4a5a497be5ad7e32))
* **events:** preserve purge request and completion lineage ([34ccb51](https://github.com/cedricziel/folio/commit/34ccb518098cba157da6ef17bf0d47d38b5705b7))
* **events:** preserve purge request and completion lineage ([#289](https://github.com/cedricziel/folio/issues/289)) ([d8df7e6](https://github.com/cedricziel/folio/commit/d8df7e6fe8174da87219dd61a28c7df992811ba0))
* **events:** publish precise document metadata transitions ([#271](https://github.com/cedricziel/folio/issues/271)) ([ce6ac01](https://github.com/cedricziel/folio/commit/ce6ac01c5edee02bceac3743259e6c7ec2837f4a))
* **events:** publish vault-scoped document moves ([87dab4c](https://github.com/cedricziel/folio/commit/87dab4c8531e2648da1cbf6d36d4f342d5628fd9))
* **events:** publish vault-scoped document moves ([#284](https://github.com/cedricziel/folio/issues/284)) ([b04292f](https://github.com/cedricziel/folio/commit/b04292f723c1d82bfab4b22caac4192dade9f724))
* **infra:** persist saved views with transactional events ([df16679](https://github.com/cedricziel/folio/commit/df1667911ae2b0bcf0d718b4a5d6fd4a4e3cabef))
* **infra:** persist saved views with transactional events ([#275](https://github.com/cedricziel/folio/issues/275)) ([0ddd6a5](https://github.com/cedricziel/folio/commit/0ddd6a5c4e9ac49955e2815d36ecc4d429d48bc7))
* **infra:** persist stable metadata select options ([bf00087](https://github.com/cedricziel/folio/commit/bf00087372f47a75a8e112e21cf1de6c650f21c7))
* **infra:** persist stable metadata select options ([#294](https://github.com/cedricziel/folio/issues/294)) ([0038e97](https://github.com/cedricziel/folio/commit/0038e97d1713c8718167d0d97be09dca5d694c4d))
* **infra:** persist vault-scoped metadata fields ([43da880](https://github.com/cedricziel/folio/commit/43da8808abef0983ce10567f2f68d526e9ec011a))
* **infra:** persist vault-scoped metadata fields ([#285](https://github.com/cedricziel/folio/issues/285)) ([f48a638](https://github.com/cedricziel/folio/commit/f48a63820e05fde0ce247a513900591d10a76e19))
* **infra:** publish document metadata deltas transactionally ([a722013](https://github.com/cedricziel/folio/commit/a722013a2d1fb86e9a935b26bb6d0ea9a8a6bb91))
* **infra:** store processing stage runs ([116eee7](https://github.com/cedricziel/folio/commit/116eee7c139d7373ae7b6a1b7e868f5a88b65d27))
* **ingest:** persist outcomes with transactional events ([a0f50b8](https://github.com/cedricziel/folio/commit/a0f50b877e25cd46af58d58a765fef23ba5915be))
* **ingest:** persist outcomes with transactional events ([#293](https://github.com/cedricziel/folio/issues/293)) ([ff7c20e](https://github.com/cedricziel/folio/commit/ff7c20e3e199172592d8fa9ddae211d7172097e1))
* **ingest:** produce item outcomes and show them per source ([#309](https://github.com/cedricziel/folio/issues/309)) ([5298d05](https://github.com/cedricziel/folio/commit/5298d053e5a886be07eff216b1e26d8991f070bd))
* **ingest:** publish item outcomes and source health from the pipeline ([435563c](https://github.com/cedricziel/folio/commit/435563c7d5dd76db13640f54bbcc8747d2ae416d))
* **processing:** fence OCR stage transitions and recovery ([#307](https://github.com/cedricziel/folio/issues/307)) ([a794228](https://github.com/cedricziel/folio/commit/a7942282dd80a8c507fe352aa6c4130fea6de8d5))
* **queue:** fence OCR stage transitions and failure recovery ([7c6ba1d](https://github.com/cedricziel/folio/commit/7c6ba1d02d5247f167235db125e6dc4162f78978))
* **sources:** retain managed sources with lifecycle events ([ca0a1e7](https://github.com/cedricziel/folio/commit/ca0a1e7c1b8e39b112c7505c5f7599d9df2d1483))
* **sources:** retain managed sources with lifecycle events ([#311](https://github.com/cedricziel/folio/issues/311)) ([ab1abf3](https://github.com/cedricziel/folio/commit/ab1abf3240fecba12d0cb4d5e0366b096c173b4a))
* **storage:** add document entry ownership and retry receipts ([86d4451](https://github.com/cedricziel/folio/commit/86d44514237e92f95ec9256ed12be6b26fe521cb))
* **storage:** add document entry ownership and retry receipts ([#273](https://github.com/cedricziel/folio/issues/273)) ([644d300](https://github.com/cedricziel/folio/commit/644d300ee5471287601fc3e7783962109e9644d1))
* **storage:** persist document entries with atomic event receipts ([8d95743](https://github.com/cedricziel/folio/commit/8d957438b84cdb1022ec2f738d12b0b989596812))
* **storage:** persist document entries with atomic event receipts ([#277](https://github.com/cedricziel/folio/issues/277)) ([8711642](https://github.com/cedricziel/folio/commit/8711642db409ca775c3b4a19fbc6237556132197))
* **taxonomy:** retain classifications with audited trash and restore ([3240af8](https://github.com/cedricziel/folio/commit/3240af8110ad74f3d74d8046422aa4b2aadfe2d0))
* **taxonomy:** retain classifications with audited trash and restore ([#279](https://github.com/cedricziel/folio/issues/279)) ([6e5532f](https://github.com/cedricziel/folio/commit/6e5532fbc373e287ec89211c3a66bf9cb5d57d9e))
* **ui:** show document processing stages ([0f8575b](https://github.com/cedricziel/folio/commit/0f8575b4c2a2fdbc8a6f1ac89850d98cfbc162e2))
* **ui:** show document processing stages ([#281](https://github.com/cedricziel/folio/issues/281)) ([a3c5e02](https://github.com/cedricziel/folio/commit/a3c5e0264c979dd4ae730d698d678c55d57b4076))
* **vaults:** manage vault lifecycle and ownership ([29753ef](https://github.com/cedricziel/folio/commit/29753ef8d1df56d8704cd0a657d528de3eb7cd5a))
* **vaults:** manage vault lifecycle and ownership ([#317](https://github.com/cedricziel/folio/issues/317)) ([5d8b39a](https://github.com/cedricziel/folio/commit/5d8b39af2c90b8359602136ee663dd7cfd588d8c))
* **web:** add document notes and comments ([51e2008](https://github.com/cedricziel/folio/commit/51e2008fb21d3dcb0bde3321e9d747c0406ba914))
* **web:** add document notes and comments ([#287](https://github.com/cedricziel/folio/issues/287)) ([f9404ff](https://github.com/cedricziel/folio/commit/f9404ff664458b6249c991e14bd6077e3e85067a))
* **web:** add review controls and review and date filters ([b7d106c](https://github.com/cedricziel/folio/commit/b7d106c43bae68bdc4c5b6a8fdbafc3389fddfae))
* **web:** save and restore document views ([f78a0e5](https://github.com/cedricziel/folio/commit/f78a0e5e70acea02e23199eefe115bffce0ae729))
* **web:** save and restore document views ([#282](https://github.com/cedricziel/folio/issues/282)) ([3ff723f](https://github.com/cedricziel/folio/commit/3ff723f93e59cf5c4e6f83a54b010fbedad0185d))
* **worker:** run claimed OCR through stage fences ([1b76b30](https://github.com/cedricziel/folio/commit/1b76b30ed8a551cca8e2432ab9132a74c4d8a9f5))
* **workflows:** add bounded condition groups ([f84f47f](https://github.com/cedricziel/folio/commit/f84f47f2d8f44af77e8bc6ad8da08e814988bf72))
* **workflows:** add bounded condition groups ([#272](https://github.com/cedricziel/folio/issues/272)) ([a1b6bd5](https://github.com/cedricziel/folio/commit/a1b6bd54882bd05c71eab25468292ea0754bea9c))
* **workflows:** add typed trigger registration ([dfff5bb](https://github.com/cedricziel/folio/commit/dfff5bb63d231f2459d9267b6ed304264eacc14d))
* **workflows:** add typed trigger registration ([#280](https://github.com/cedricziel/folio/issues/280)) ([cc9ebff](https://github.com/cedricziel/folio/commit/cc9ebff0d9246bc5f93d857b68cb009f4738c164))
* **workflows:** capture event conditions and deduplicate mutations ([#299](https://github.com/cedricziel/folio/issues/299)) ([0bb21e9](https://github.com/cedricziel/folio/commit/0bb21e9425c371d4d88f1ed6bcb6682c51be89c2))
* **workflows:** deduplicate queued runs by captured mutation ([32cb0f7](https://github.com/cedricziel/folio/commit/32cb0f7820fc9f4fd6eecc07db720efdd21e54a6))
* **workflows:** dispatch precise metadata events ([10d8469](https://github.com/cedricziel/folio/commit/10d8469f3c731eb2edbfd231c9714dfcd63671e8))
* **workflows:** dispatch precise metadata events ([#291](https://github.com/cedricziel/folio/issues/291)) ([b00ab13](https://github.com/cedricziel/folio/commit/b00ab136be193b9fa0e2bed0eb096fda649d397d))
* **workflows:** match captured event subject and actor conditions ([152baa1](https://github.com/cedricziel/folio/commit/152baa125ea4769fb5dec640e235e40a1f5cdb57))
* **workflows:** retain workflow configurations with audited history ([39ba831](https://github.com/cedricziel/folio/commit/39ba831dfab1efff138b3e81a8eee298de2b690e))
* **workflows:** retain workflow configurations with audited history ([#312](https://github.com/cedricziel/folio/issues/312)) ([44a9d5a](https://github.com/cedricziel/folio/commit/44a9d5add94a739719986f82a15c40f0dbc68275))


### Bug Fixes

* **api:** describe entry success responses in OpenAPI ([e59137b](https://github.com/cedricziel/folio/commit/e59137b46fd1ae5ab32fdfacb280f53da19e8fe4))
* **api:** keep page size on outcome links and log load failures ([89a0906](https://github.com/cedricziel/folio/commit/89a09065d171dd873bf384fa366e537688bf4cf1))
* **api:** log outcome load errors with Debug and declare page bounds ([ae7929f](https://github.com/cedricziel/folio/commit/ae7929fe5889eaeba1a6b38994595474a8d325ec))
* **apple:** assign the source activity error on the view model ([0efe253](https://github.com/cedricziel/folio/commit/0efe25385f2434f6af2caefc7f3a25e0673f2271))
* **apple:** build classification management in the UI test fixtures ([5a4dcf1](https://github.com/cedricziel/folio/commit/5a4dcf129317b96f10ede21ebbc1204f384c81f5))
* **apple:** drop refresh results that a sign-out or newer sign-in superseded ([f894a84](https://github.com/cedricziel/folio/commit/f894a841360703f78cd49354dbe6d0f5f02be908))
* **apple:** drop refresh results that a sign-out or newer sign-in superseded ([#302](https://github.com/cedricziel/folio/issues/302)) ([3b07f42](https://github.com/cedricziel/folio/commit/3b07f424781fdad6010dbd29daf06e98544ebaea))
* **apple:** drop the duplicate fixture scope and clarify sheet checks ([b884c62](https://github.com/cedricziel/folio/commit/b884c62e408650647d07c9a829d9dac7d76e244d))
* **apple:** keep a saved document date when a slower refresh returns ([07c5a9e](https://github.com/cedricziel/folio/commit/07c5a9e3ef84ec3a9526d89731abb5690e6320e9))
* **apple:** keep trashed classification names and refresh them after edits ([35ab205](https://github.com/cedricziel/folio/commit/35ab205e1d182398a4423a62436fd1745197f5a3))
* **apple:** recover discussion drafts from rejected and stale writes ([65d53ac](https://github.com/cedricziel/folio/commit/65d53ac52ea7021fcf5b0d9fcf346c8106c639dc))
* **apple:** report unreadable classification responses through the shared call path ([f6d100f](https://github.com/cedricziel/folio/commit/f6d100f7f13c6811550b4f3e3370a9c66e1e3082))
* **apple:** trim classification names and label additions per entry ([5dde2d2](https://github.com/cedricziel/folio/commit/5dde2d223077754c5cfa545139cc38d6a1a2d22d))
* **auth:** require a vault management scope for bearer vault changes ([caec7e9](https://github.com/cedricziel/folio/commit/caec7e9bcb3846d1286c7c5e9ca905887171bf80))
* **auth:** revoke pending authorization codes when disconnecting a client ([685a930](https://github.com/cedricziel/folio/commit/685a930915d7bd139d400e5449549769f6491942)), closes [#163](https://github.com/cedricziel/folio/issues/163)
* **auth:** revoke pending authorization codes when disconnecting a client ([#303](https://github.com/cedricziel/folio/issues/303)) ([a3187ed](https://github.com/cedricziel/folio/commit/a3187edecd8b455adb5691848c10f70aa12c4b15)), closes [#163](https://github.com/cedricziel/folio/issues/163)
* **core:** bound URLs by their normalized length ([905330d](https://github.com/cedricziel/folio/commit/905330d222fa80e3996d6dda7f5995932bafb758))
* **core:** require an explicit value in metadata changes ([4a8c3a2](https://github.com/cedricziel/folio/commit/4a8c3a2154f7b1c2abc3a6f1485e019deb85ebe2))
* **db:** surface stale and deadlocked metadata writes as conflicts ([be0cc1e](https://github.com/cedricziel/folio/commit/be0cc1e2feb829691148a3cc4b827db880d8d5c2))
* **documents:** attribute actorless unreviews to the system ([a77f25e](https://github.com/cedricziel/folio/commit/a77f25e90e79ba76db559dc9631d932a5a3e71d6))
* **documents:** attribute review decisions to the reviewer ([3b443cd](https://github.com/cedricziel/folio/commit/3b443cd0d78b23eb53b0da3d11d64b5ce35d61b0))
* **documents:** keep attribution on status-only changes ([a5ace71](https://github.com/cedricziel/folio/commit/a5ace716beb4d2b6c63e60d7f68cb995aad8edf7))
* **documents:** refuse moves into deleted vaults ([0b2761d](https://github.com/cedricziel/folio/commit/0b2761d9fd351004520058549d1a59a8cc21c3ca))
* **ingest:** keep sources running when a vault lookup fails ([3a69d5c](https://github.com/cedricziel/folio/commit/3a69d5c67bfdbb754ce00ddc66c3654453ed359f))
* **ingest:** let active sources renew claims left by deleted sources ([431819c](https://github.com/cedricziel/folio/commit/431819c7798b11351beb54dbc0ca86eb27910711))
* **ingest:** reject observed items for a vault deleted mid-poll ([0c7854d](https://github.com/cedricziel/folio/commit/0c7854db14e66892445ea6cde55b0b9e5196e88e))
* **ingest:** restart sources whose poll task stopped ([85ae648](https://github.com/cedricziel/folio/commit/85ae6481cd1d66e4cd858584d1c2f1e7e234f511))
* **ingest:** store a fixed reason instead of raw source errors ([a07c68f](https://github.com/cedricziel/folio/commit/a07c68fc093aa3209a5d7710a219f5c0f8b511c9))
* **mcp:** detach retained deleted tags by name ([6655abd](https://github.com/cedricziel/folio/commit/6655abde883b1d7f01f72898261de0f7e59f6906))
* **processing:** commit OCR completion with its event ([df2c014](https://github.com/cedricziel/folio/commit/df2c014b25dffc610b85ff25e8ef788685d6b2ad))
* **processing:** commit OCR completion with its event ([#274](https://github.com/cedricziel/folio/issues/274)) ([3aa4d1f](https://github.com/cedricziel/folio/commit/3aa4d1f3be37c7fd49df0524ab152534f0aef9d6))
* **processing:** hold the vault while completing OCR and skip deleted vaults in repair ([b30a56d](https://github.com/cedricziel/folio/commit/b30a56dca7df84c5bd1ea878901d9e957f3b6328))
* **processing:** keep OCR results when a newer group owns embedding ([5fd18f0](https://github.com/cedricziel/folio/commit/5fd18f0c693b6b0a1215dd91bff630613be96965))
* **processing:** reject invalid embedding batches ([#268](https://github.com/cedricziel/folio/issues/268)) ([b40a353](https://github.com/cedricziel/folio/commit/b40a353b59ab5641d1757aa3777618951801fb12))
* **processing:** respect disabled embedding on OCR completion ([4f9eecb](https://github.com/cedricziel/folio/commit/4f9eecbb5146ea07f75e5d03f9d0e5c98bb1b956))
* **processing:** retain queued scope and event lineage ([30fbe4e](https://github.com/cedricziel/folio/commit/30fbe4e06d1f4f9b2cdf127943881004c6c13051))
* **processing:** retain queued scope and event lineage ([#288](https://github.com/cedricziel/folio/issues/288)) ([d56afe4](https://github.com/cedricziel/folio/commit/d56afe42527bd5c19fdda48665e76b24daf92265))
* **processing:** skip document work in deleted vaults ([a3fc41f](https://github.com/cedricziel/folio/commit/a3fc41ff2dbc2e8e492785e3186324824b83d0cf))
* **queue:** keep recovering expired jobs after one fails ([83b0729](https://github.com/cedricziel/folio/commit/83b0729f329ad043b1a6f4c994ffd5ddf5db7552))
* **sqlite:** acquire write lock before trash snapshot ([7a6520c](https://github.com/cedricziel/folio/commit/7a6520c95479bf10a99c9bac2d59ff5e6f6b0c05))
* **sqlite:** acquire write lock before trash snapshot ([#298](https://github.com/cedricziel/folio/issues/298)) ([68c9723](https://github.com/cedricziel/folio/commit/68c9723fdd3d584a6ac25c35f87bc8399ce16338))
* **taxonomy:** keep retained tags when replacing a document's tags ([5772daa](https://github.com/cedricziel/folio/commit/5772daaaad2cbc5530d460ab799c5e36c3a98795))
* **ui:** keep extraction recovery guidance in one place ([949995e](https://github.com/cedricziel/folio/commit/949995e4037eb6556a1f372f1850bdd284115c5e))
* **vaults:** attribute provisioned vaults and ignore other members' defaults ([9e3536f](https://github.com/cedricziel/folio/commit/9e3536fb10985e7a63b4e9fb9af84e4758fb564b))
* **vaults:** bootstrap the instance default without a lifecycle event ([b6b084e](https://github.com/cedricziel/folio/commit/b6b084e90072520379b2d0e1db20b1ce530ca106))
* **vaults:** limit member lists to owners ([657f430](https://github.com/cedricziel/folio/commit/657f430a20daf4a2de26b9b4a01a1646894a96c6))
* **vaults:** satisfy lint and the hidden sidebar counts after merging main ([005619d](https://github.com/cedricziel/folio/commit/005619dc1e661e3ff669fb5d913cd0b47f9a654e))
* **web:** keep review filters in saved views and reviewed inbox results ([72d23a6](https://github.com/cedricziel/folio/commit/72d23a6efd3d4b3fa7b4be90d945dbd881c1b29b))
* **web:** keep saved entries visible across pagination ([cdf9c57](https://github.com/cedricziel/folio/commit/cdf9c570514d26c4194bf5adac97bdb61eda0c8c))
* **web:** stack source rows on narrow screens ([7f5fef2](https://github.com/cedricziel/folio/commit/7f5fef2158000cd2dedda15ceefea6d1f5239efa))
* **workflows:** drop the stray run status binding ([2e82aff](https://github.com/cedricziel/folio/commit/2e82affaa0e8d11fc0a55473b0935fe3e924e366))
* **workflows:** stop in-flight runs once their workflow is deleted ([bc021e9](https://github.com/cedricziel/folio/commit/bc021e9ddaeecae2e30bdb2a86109d51cc4159e9))


### Performance Improvements

* **events:** share live events across SSE subscribers ([156d786](https://github.com/cedricziel/folio/commit/156d786e30abdfc94a1e376d10be4d9a7900c2c6))

## [0.8.0](https://github.com/cedricziel/folio/compare/v0.7.0...v0.8.0) (2026-11-02)


### Features

* **api:** manage and enforce personal token permissions ([bc487d1](https://github.com/cedricziel/folio/commit/bc487d135f3d436b818729dde01f88362328fd69))
* **api:** serve authenticated document thumbnails ([e7702c2](https://github.com/cedricziel/folio/commit/e7702c253818724b16d6d3b0c15ccea4e462b22f))
* **api:** serve authenticated document thumbnails ([#247](https://github.com/cedricziel/folio/issues/247)) ([56bdb1b](https://github.com/cedricziel/folio/commit/56bdb1b1e99e9a821222b139e9bc69a4cc468f5f))
* **apple:** cache and display document row thumbnails ([44d407d](https://github.com/cedricziel/folio/commit/44d407d2c91135c3128d6f17ffa703f61a2372c0))
* **apple:** cache and display document row thumbnails ([#255](https://github.com/cedricziel/folio/issues/255)) ([bf05971](https://github.com/cedricziel/folio/commit/bf059719ea8184418296e8d6459de178330468ab))
* **apple:** provide authenticated File Provider thumbnails ([b40d510](https://github.com/cedricziel/folio/commit/b40d510def63ea4cbc6887e02b48deec3caf79de))
* **apple:** provide authenticated File Provider thumbnails ([#253](https://github.com/cedricziel/folio/issues/253)) ([2da7bff](https://github.com/cedricziel/folio/commit/2da7bff5829fdcff2466924298705094e37edf03))
* **apple:** retain document lists beside wide previews ([895a693](https://github.com/cedricziel/folio/commit/895a69306099a05f8e73f0f719bfd036a2fbf9b8))
* **apple:** retain document lists beside wide previews ([#228](https://github.com/cedricziel/folio/issues/228)) ([08e4af9](https://github.com/cedricziel/folio/commit/08e4af92fd45978c947eae4236d2dd3b78d892e6))
* **auth:** add scoped personal access tokens ([072251f](https://github.com/cedricziel/folio/commit/072251f22802d82aa3ad1e90c93bc07f2819ef85))
* **core:** define file identity and revision storage keys ([3a6a96d](https://github.com/cedricziel/folio/commit/3a6a96dbfa8e797f3e4e0405499f3f7393b4bed1))
* **core:** define file identity and revision storage keys ([#263](https://github.com/cedricziel/folio/issues/263)) ([e8958ea](https://github.com/cedricziel/folio/commit/e8958ea78c25caf59b6a3a0a968bf00be9bbae57))
* **core:** define versioned saved-view contracts ([1bd34fa](https://github.com/cedricziel/folio/commit/1bd34fa65647f04cd3041e50aacf76467a16d501))
* **core:** define versioned saved-view contracts ([#264](https://github.com/cedricziel/folio/issues/264)) ([48a49a6](https://github.com/cedricziel/folio/commit/48a49a628551ee8e41a0a3d04520abfc72de7fec))
* **core:** derive precise document metadata transitions ([17e025a](https://github.com/cedricziel/folio/commit/17e025a5246342ad13b72a5e8076974a12fcd272))
* **core:** derive precise document metadata transitions ([#261](https://github.com/cedricziel/folio/issues/261)) ([3355716](https://github.com/cedricziel/folio/commit/3355716bf4a5fb7f3e676e73785994b8c0aaf7d2))
* **core:** model document dates and explicit review decisions ([777b949](https://github.com/cedricziel/folio/commit/777b9492ae4626be426088cc591e1990536f1ff5))
* **core:** model document dates and explicit review decisions ([#262](https://github.com/cedricziel/folio/issues/262)) ([b650ecc](https://github.com/cedricziel/folio/commit/b650ecc51db5cf2b62dd321a528da3d0c4378b3e))
* **core:** require explicit vault ownership on domain models ([7e7e010](https://github.com/cedricziel/folio/commit/7e7e0107e4d83ac9d3653598968a2b4bf62781a8))
* **core:** require explicit vault ownership on domain models ([#260](https://github.com/cedricziel/folio/issues/260)) ([e635500](https://github.com/cedricziel/folio/commit/e635500b50001842992f2259d1d5f702fc257d04))
* **core:** scope mutation actors to authenticated requests ([c801b46](https://github.com/cedricziel/folio/commit/c801b46b2a7426562d40bdc2be895e9ac00bc9b7))
* **core:** scope mutation actors to authenticated requests ([#258](https://github.com/cedricziel/folio/issues/258)) ([3358bb3](https://github.com/cedricziel/folio/commit/3358bb39208e4970eb78eaa71fa457cdd486391a))
* **core:** validate typed metadata values exactly ([8f5cd47](https://github.com/cedricziel/folio/commit/8f5cd47e9275bdea673802db60147fbfe6a686e8))
* **core:** validate typed metadata values exactly ([#259](https://github.com/cedricziel/folio/issues/259)) ([d356183](https://github.com/cedricziel/folio/commit/d35618363509284c41bed910aca362d07c7f158b))
* **events:** add versioned transactional domain envelopes ([f2072e0](https://github.com/cedricziel/folio/commit/f2072e0ca23c5b98596885e98627e60e70b4bb82))
* **events:** add versioned transactional domain envelopes ([#265](https://github.com/cedricziel/folio/issues/265)) ([154c484](https://github.com/cedricziel/folio/commit/154c484d943dd50cd9d6086f84122678646435e8))
* **integrations:** add shortcuts and scoped personal tokens ([#251](https://github.com/cedricziel/folio/issues/251)) ([2ff04be](https://github.com/cedricziel/folio/commit/2ff04be693d61cabf40d95c56c210812ddc6119c))
* **web:** add integration shortcuts and token controls ([f7d6dc4](https://github.com/cedricziel/folio/commit/f7d6dc43e88a77660dd41d8f2eab83d2f3baf97a))


### Bug Fixes

* **apple:** expose Mac settings and account commands ([#227](https://github.com/cedricziel/folio/issues/227)) ([080e948](https://github.com/cedricziel/folio/commit/080e94878a1f968df67def9e8a77befd505a74c3))
* **apple:** preserve the filename in shared document titles ([de6a73e](https://github.com/cedricziel/folio/commit/de6a73ecc8761a1809271b17474e3549e2abbbd0))
* **apple:** preserve the filename in shared document titles ([#248](https://github.com/cedricziel/folio/issues/248)) ([29ca4f6](https://github.com/cedricziel/folio/commit/29ca4f6672adecd4e72652f43882ee2c97c97b76))
* **auth:** preserve browser session authentication ([816482a](https://github.com/cedricziel/folio/commit/816482a5bc4f3344154b2e243caed982598192fa))
* **events:** preserve origin and metadata through delayed delivery ([d1703f4](https://github.com/cedricziel/folio/commit/d1703f48472c52c6a6212dceff44e7dc79e63572))
* **events:** preserve origin and metadata through delayed delivery ([#252](https://github.com/cedricziel/folio/issues/252)) ([a0671ba](https://github.com/cedricziel/folio/commit/a0671ba0429f9f027013cb79b8cb6355ac779d53))
* **ingest:** bound IMAP operations and discard timed-out sessions ([110fb6d](https://github.com/cedricziel/folio/commit/110fb6d470f7e4b29610defe0fca3dc8385ab0b6))
* **ingest:** bound IMAP operations and discard timed-out sessions ([#243](https://github.com/cedricziel/folio/issues/243)) ([ef53979](https://github.com/cedricziel/folio/commit/ef539790daf75128b8e73b41b5d3b0cd7583fabf))
* **ingest:** claim watched files before reading and cleanup ([f149e3c](https://github.com/cedricziel/folio/commit/f149e3c3291f52e1ddea669fd1cde4269393b044))
* **ingest:** claim watched files before reading and cleanup ([#240](https://github.com/cedricziel/folio/issues/240)) ([6739c4b](https://github.com/cedricziel/folio/commit/6739c4b5c8e8da6c5ff0e108abe7c07fbcdb5f1c)), closes [#145](https://github.com/cedricziel/folio/issues/145)
* **ingest:** preserve inputs while matching imports are pending ([#231](https://github.com/cedricziel/folio/issues/231)) ([67652ef](https://github.com/cedricziel/folio/commit/67652ef977bc054853d536f5cd5b6f46f12e5a8a)), closes [#147](https://github.com/cedricziel/folio/issues/147)
* **ingest:** publish creation only after original finalization ([f6d6ea5](https://github.com/cedricziel/folio/commit/f6d6ea53fae5f7c3d771d36290b026087d2f76ae))
* **ingest:** publish creation only after original finalization ([#244](https://github.com/cedricziel/folio/issues/244)) ([8fc9626](https://github.com/cedricziel/folio/commit/8fc9626ed4131eddfe51269454a1809598e42677))
* **ingest:** recover interrupted imports with fenced document identity ([58edf93](https://github.com/cedricziel/folio/commit/58edf93d12dcaf9beddc0b451b627ee9d11a1cf7))
* **ingest:** recover interrupted imports with fenced document identity ([#242](https://github.com/cedricziel/folio/issues/242)) ([c52756f](https://github.com/cedricziel/folio/commit/c52756f2c2de25e1969969eb6eb87176aa1fa31f))
* **ingest:** scope fallback mail identity to mailbox validity ([#234](https://github.com/cedricziel/folio/issues/234)) ([941ea7f](https://github.com/cedricziel/folio/commit/941ea7fa686872217938522d7ec30e4a6431bc54)), closes [#146](https://github.com/cedricziel/folio/issues/146)
* **integrations:** align tokens with current API and migrations ([cb8f925](https://github.com/cedricziel/folio/commit/cb8f92514fe697f818937177e10ff2f979032252))
* **mcp:** authorize vocabulary creation at the write boundary ([96f69c0](https://github.com/cedricziel/folio/commit/96f69c061300168b9a2dc5158cd02138daaa99fb))
* **mcp:** enforce vault permissions and session ownership ([a2970c9](https://github.com/cedricziel/folio/commit/a2970c9ddc4c6cee167b704753fd6eed52ec0653))
* **outbox:** persist immutable document context with each event ([e237564](https://github.com/cedricziel/folio/commit/e2375649d5082cca0aa6eeef01ba903308a7ff0f))
* **outbox:** persist immutable document context with each event ([#246](https://github.com/cedricziel/folio/issues/246)) ([00ec34d](https://github.com/cedricziel/folio/commit/00ec34d04c874bf025219834ee81b85aa6fde817))
* **queue:** protect active jobs with renewable leases ([#237](https://github.com/cedricziel/folio/issues/237)) ([c6a49af](https://github.com/cedricziel/folio/commit/c6a49aff511849303ab33e817ee523e9ae4e1e9a)), closes [#138](https://github.com/cedricziel/folio/issues/138)
* **ui:** complete scoped interface transitions ([#223](https://github.com/cedricziel/folio/issues/223)) ([d066e20](https://github.com/cedricziel/folio/commit/d066e201a1fba57bfb2d4aaedafa8017bb43fdb3))
* **ui:** identify upload retry buttons by filename ([8acfb22](https://github.com/cedricziel/folio/commit/8acfb22c4257879066ffa3eee488b2979b6abd02))
* **ui:** separate upload dismissal from cancellation ([#241](https://github.com/cedricziel/folio/issues/241)) ([43c6484](https://github.com/cedricziel/folio/commit/43c6484c8470166818e4d1b7b918e25198da82b6))
* **web:** unify input styling across forms ([dea2e08](https://github.com/cedricziel/folio/commit/dea2e080d973cd54f40d6f928711144c25500559))
* **web:** unify input styling across forms ([#249](https://github.com/cedricziel/folio/issues/249)) ([cc1ef63](https://github.com/cedricziel/folio/commit/cc1ef63731ce5d55f5e40ed502748baab3eec766))

## [0.7.0](https://github.com/cedricziel/folio/compare/v0.6.0...v0.7.0) (2026-11-02)


### ⚠ BREAKING CHANGES

* **apple:** require vault-aware servers and identifiers ([#220](https://github.com/cedricziel/folio/issues/220))
* **apple:** require vault-aware servers and identifiers
* remove runtime backward-compatibility paths ([#206](https://github.com/cedricziel/folio/issues/206))
* **apple:** remove installation identity migration
* **auth:** require resource-specific MCP metadata discovery
* **vaults:** remove automatic archive claims
* **storage:** remove support for previous object layouts
* **config:** remove obsolete provider and environment aliases

### Features

* **api:** combine literal search with paged document filters ([ac54777](https://github.com/cedricziel/folio/commit/ac547777ebf530827050c56b9c199a15334e5e37))
* **api:** combine literal search with paged document filters ([#208](https://github.com/cedricziel/folio/issues/208)) ([fa3792e](https://github.com/cedricziel/folio/commit/fa3792e4a0b86c642b33d41602ccd30f25e5d58e))
* **api:** expose authorized paged document browsing ([3c7000a](https://github.com/cedricziel/folio/commit/3c7000a7ce7d78d802d281ec14d4770db1d4674b))
* **api:** expose authorized paged document browsing ([#205](https://github.com/cedricziel/folio/issues/205)) ([32e9f6c](https://github.com/cedricziel/folio/commit/32e9f6c3f34612f20418ceed618d0ce3ee20ee22))
* **apple:** add document drag-and-drop imports ([f07f6e9](https://github.com/cedricziel/folio/commit/f07f6e91ea45285dcf6e4edce6ec619d0fd81ec7))
* **apple:** add document drag-and-drop imports ([#219](https://github.com/cedricziel/folio/issues/219)) ([b079f30](https://github.com/cedricziel/folio/commit/b079f30e91eb447f8365c4fa0531ebd6d19cacfa))
* **apple:** add optional biometric app locking ([4c741c4](https://github.com/cedricziel/folio/commit/4c741c41d21b197db471d246e732f54a72ff8ba2))
* **apple:** add optional biometric app locking ([#216](https://github.com/cedricziel/folio/issues/216)) ([5639e38](https://github.com/cedricziel/folio/commit/5639e38dece475612863c4b7f76e2e4fb874cd8b))
* **apple:** browse documents with bounded pages ([53c35d8](https://github.com/cedricziel/folio/commit/53c35d8765a3ecd6e8946a6835608aab021471d8))
* **apple:** browse documents with bounded pages ([#218](https://github.com/cedricziel/folio/issues/218)) ([ed98bf7](https://github.com/cedricziel/folio/commit/ed98bf78cfa13c49a02b04beadaa1d298269276a))
* **apple:** restore trashed documents with native undo ([5889989](https://github.com/cedricziel/folio/commit/5889989eafbf204d680e219bce9c8199a0ef3b8b))
* **apple:** restore trashed documents with native undo ([#226](https://github.com/cedricziel/folio/issues/226)) ([a306c0b](https://github.com/cedricziel/folio/commit/a306c0b28beb6e0fda63121865228e8b96647174))
* **apple:** scope vault browsing and file provider folders ([db5eb16](https://github.com/cedricziel/folio/commit/db5eb16eebe115f0f00ce27262205e2e828c5d6a))
* **documents:** make deletion recoverable with Trash ([#217](https://github.com/cedricziel/folio/issues/217)) ([08a7fb0](https://github.com/cedricziel/folio/commit/08a7fb0c40ec266f4c4133ea844bc8890179b0ab))
* **documents:** move deleted documents to recoverable trash ([2d032d5](https://github.com/cedricziel/folio/commit/2d032d5ab6fbbd6b61eb4d520141993a4c3507f5))
* **vaults:** add library selection across web and Apple ([#210](https://github.com/cedricziel/folio/issues/210)) ([376887a](https://github.com/cedricziel/folio/commit/376887aeba7280a6d3db14ae2cdb39b47438edb4))
* **vaults:** add scoped library selection to the web app ([aa0e40c](https://github.com/cedricziel/folio/commit/aa0e40c6503ce5a2f72fe10a0e16b9ad57c4e6d9))


### Bug Fixes

* **api:** bound literal search term count ([0abc45d](https://github.com/cedricziel/folio/commit/0abc45d8b92eba2f85cb6006c1135d7a1c1b487a))
* **apple:** protect scans and resume partial uploads ([3651a2c](https://github.com/cedricziel/folio/commit/3651a2cfb9559c9007099655787f510e782b5d39))
* **apple:** recover sessions without losing the selected server ([ce4514a](https://github.com/cedricziel/folio/commit/ce4514aebc3e7a021f894c136cee0aab6b82731d))
* **apple:** recover sessions without losing the selected server ([#221](https://github.com/cedricziel/folio/issues/221)) ([01288b4](https://github.com/cedricziel/folio/commit/01288b442598adcda75a3809e6a9a4980a54809a))
* **apple:** retain attachment failures and original filenames ([3361ff0](https://github.com/cedricziel/folio/commit/3361ff082a4040654b33ecb51ec61d074fba9bb7))
* **apple:** retain attachment failures and original filenames ([#230](https://github.com/cedricziel/folio/issues/230)) ([f56ba08](https://github.com/cedricziel/folio/commit/f56ba08065d4ebbc0e449ea34ecd6824e315ac56)), closes [#167](https://github.com/cedricziel/folio/issues/167) [#168](https://github.com/cedricziel/folio/issues/168)
* **apple:** route inbox taps through the document path ([4289e70](https://github.com/cedricziel/folio/commit/4289e7051b2b72e019b9a0431c17c15e4c95e9ba))
* **apple:** route inbox taps through the document path ([#212](https://github.com/cedricziel/folio/issues/212)) ([523bd05](https://github.com/cedricziel/folio/commit/523bd05ecd8e2e0329572cc839d1c4ed39296e4c))
* **apple:** support increased contrast in custom colors ([d74b0ce](https://github.com/cedricziel/folio/commit/d74b0ce3c9fe9932dce6585c49e3f1c178c97962))
* **auth:** reject mismatched forwarded sessions ([88e9dc6](https://github.com/cedricziel/folio/commit/88e9dc6166a127e958ec3f2c3a861385ee55cbbe))
* **auth:** reject mismatched forwarded sessions ([#232](https://github.com/cedricziel/folio/issues/232)) ([707b29a](https://github.com/cedricziel/folio/commit/707b29a24ec650f06141fcc7e71764e395743779))
* **auth:** replace deprecated XNonce conversions ([8ebabb2](https://github.com/cedricziel/folio/commit/8ebabb2e2e7c1560ac0c6fa2ab167a694ce474bb))
* **ci:** allow cold simulator startup in navigation tests ([a8f6f02](https://github.com/cedricziel/folio/commit/a8f6f0282c1aeb6243a14640e9c4b39472621719))
* **config:** retain global AI provider configuration ([f47c34b](https://github.com/cedricziel/folio/commit/f47c34b841537e640b528015c45b646cc67d4999))
* **ingest:** restrict IMAP cleanup to imported messages ([1051f37](https://github.com/cedricziel/folio/commit/1051f37ce03defeb4583ecffe489032cda914eef))
* **ingest:** restrict IMAP cleanup to imported messages ([#211](https://github.com/cedricziel/folio/issues/211)) ([ea134e2](https://github.com/cedricziel/folio/commit/ea134e26a3c1e407c0becd3e60a408b30a5d2b6e))
* **mcp:** bound original file reads before buffering ([3e79634](https://github.com/cedricziel/folio/commit/3e796347c9fe91d984132a6396a9cd4b3b66dbc4))
* **mcp:** bound original file reads before buffering ([#233](https://github.com/cedricziel/folio/issues/233)) ([6214f7e](https://github.com/cedricziel/folio/commit/6214f7ea2ff2e9d59622a183c344eb0d061cd9cc)), closes [#139](https://github.com/cedricziel/folio/issues/139)
* **settings:** restrict global controls to administrators ([ceae988](https://github.com/cedricziel/folio/commit/ceae988a43d9021b24f6b0bb746e7d38e04a961a))
* **settings:** restrict global controls to administrators ([#235](https://github.com/cedricziel/folio/issues/235)) ([52bdc10](https://github.com/cedricziel/folio/commit/52bdc101b7505f1e7d331f8f8044d8f2efb8444b))
* **ui:** ignore stale command palette results ([9488758](https://github.com/cedricziel/folio/commit/94887588d03405bffbcbde2d4434c09196edf4fa))
* **ui:** ignore stale command palette results ([#239](https://github.com/cedricziel/folio/issues/239)) ([ff479ec](https://github.com/cedricziel/folio/commit/ff479ecf4edb5aa3ed3f2e29eee7716db1b12e99))
* **ui:** render document tags with DOM APIs ([585fa79](https://github.com/cedricziel/folio/commit/585fa790553234c9a04407f11c753a7876a7d23d))
* **ui:** render document tags with DOM APIs ([#236](https://github.com/cedricziel/folio/issues/236)) ([fdb5152](https://github.com/cedricziel/folio/commit/fdb5152da50307422082fc7ea258a80a1df44fce))


### Code Refactoring

* **apple:** remove installation identity migration ([15e8f26](https://github.com/cedricziel/folio/commit/15e8f26db6c12d1e905de2c9a3a221b0fbeb2f0f))
* **apple:** require vault-aware servers and identifiers ([eb8fd0e](https://github.com/cedricziel/folio/commit/eb8fd0e89b870149121371d4253f17a40c839486))
* **apple:** require vault-aware servers and identifiers ([#220](https://github.com/cedricziel/folio/issues/220)) ([ac17501](https://github.com/cedricziel/folio/commit/ac17501f4d5691c015c9ef174717ea90ebb65457))
* **auth:** require resource-specific MCP metadata discovery ([bf76628](https://github.com/cedricziel/folio/commit/bf76628dc2d3804843904179f3c9161583065b4e))
* **config:** remove obsolete provider and environment aliases ([f3e17c4](https://github.com/cedricziel/folio/commit/f3e17c46d1c20ac4dd306bdb774b949b5f46f50b))
* remove runtime backward-compatibility paths ([#206](https://github.com/cedricziel/folio/issues/206)) ([73f274e](https://github.com/cedricziel/folio/commit/73f274e89e30fa7f5e81bfdf81ed4d44249921cd))
* **storage:** remove support for previous object layouts ([035bfaa](https://github.com/cedricziel/folio/commit/035bfaa58ec1aefaf710141aca7cab641f98f0df))
* **vaults:** remove automatic archive claims ([c28f269](https://github.com/cedricziel/folio/commit/c28f26979855aa6b3c90386d1a72d379c5048cb8))

## [0.6.0](https://github.com/cedricziel/folio/compare/v0.5.0...v0.6.0) (2026-11-02)


### Features

* **apple:** add library workspace navigation ([2b12762](https://github.com/cedricziel/folio/commit/2b12762505281d5b0c9f4ca516a1ec724bbbd0b0))
* **apple:** add library workspace navigation ([#195](https://github.com/cedricziel/folio/issues/195)) ([cfdd0be](https://github.com/cedricziel/folio/commit/cfdd0bea147e688d0994312f278988a938985151))
* **infra:** add bounded document browse queries ([55cb15f](https://github.com/cedricziel/folio/commit/55cb15feef720abe5e19129c326f5e89b3f7434b))
* **infra:** add bounded document browse queries ([#193](https://github.com/cedricziel/folio/issues/193)) ([642aa16](https://github.com/cedricziel/folio/commit/642aa166f246536d2da0d4a104bf2562d0c4f86d))


### Bug Fixes

* **apple:** keep previews alive across navigation cancellation ([ff5b496](https://github.com/cedricziel/folio/commit/ff5b4969c48d6fbd85609af1a1def6829c5b226e))
* **apple:** keep previews alive across navigation cancellation ([#196](https://github.com/cedricziel/folio/issues/196)) ([9303974](https://github.com/cedricziel/folio/commit/9303974044da0bcd2145eec8903747e3119956a7))


### Performance Improvements

* **api:** batch document tag enrichment ([2126fc8](https://github.com/cedricziel/folio/commit/2126fc8d8b315eb088a5171a8abeb1b8b2ca1c0b))
* **api:** batch document tag enrichment ([#204](https://github.com/cedricziel/folio/issues/204)) ([64297c1](https://github.com/cedricziel/folio/commit/64297c13e206f9304c7ab8bf71e79af35490f389))

## [0.5.0](https://github.com/cedricziel/folio/releases/tag/v0.5.0) (2026-11-02)

This release expands local document processing and gives webhook actions distinct delivery identities.

### Before you upgrade

> [!WARNING]
> **Webhook delivery IDs now identify individual actions.** Use `X-Folio-Run` for run lookups and `X-Folio-Delivery` for deduplication. Finish pending runs before upgrading when deduplication must span the transition. ([#190](https://github.com/cedricziel/folio/pull/190))

### Added

* Configure OCR, embeddings, and processing through config files or environment variables. Fresh installations honor these defaults; saved settings take precedence. ([#182](https://github.com/cedricziel/folio/pull/182))
* Choose OCRmyPDF for local text recognition from scanned PDFs and images. The container includes its CLI. ([#185](https://github.com/cedricziel/folio/pull/185))
* Export opt-in browser and Apple telemetry through Folio, keeping export credentials on the server. ([#157](https://github.com/cedricziel/folio/pull/157))

### Fixed

* Stop retaining recovery codes and authenticator setup secrets in Turbo's page cache after navigation. ([#187](https://github.com/cedricziel/folio/pull/187))
* Reject malformed or omitted classification IDs without clearing existing metadata. Explicit empty values still clear the selected field. ([#189](https://github.com/cedricziel/folio/pull/189))

[Full changelog](https://github.com/cedricziel/folio/compare/v0.4.0...v0.5.0)

## [0.4.0](https://github.com/cedricziel/folio/compare/v0.3.1...v0.4.0) (2026-11-02)


### Features

* **mcp:** serve archive workflow skills ([5213781](https://github.com/cedricziel/folio/commit/5213781ff8f89aa6a03cd9bf03f75e94939a37c8))
* **mcp:** serve archive workflow skills ([#183](https://github.com/cedricziel/folio/issues/183)) ([7b0caba](https://github.com/cedricziel/folio/commit/7b0cabafd024e19086791edaf7271e9a1ff7ccea))


### Bug Fixes

* **apple:** bound File Provider staging filenames ([24cb80d](https://github.com/cedricziel/folio/commit/24cb80de6a5368be4543a03c329bb47ab340efdf))
* **apple:** derive document status from pipeline stages ([c3119ac](https://github.com/cedricziel/folio/commit/c3119ac0519aa9008ceafbb21ecec6f6b861edeb))
* **apple:** derive document status from pipeline stages ([#158](https://github.com/cedricziel/folio/issues/158)) ([599d81e](https://github.com/cedricziel/folio/commit/599d81e986a94ab18240580a5d13fdce46994e50))
* **apple:** isolate File Provider download handoffs ([5bbcc04](https://github.com/cedricziel/folio/commit/5bbcc04a02ab0d27594420482f76ca50ce4b8eae))
* **apple:** isolate File Provider download handoffs ([#179](https://github.com/cedricziel/folio/issues/179)) ([c809d9f](https://github.com/cedricziel/folio/commit/c809d9f402f89685e8a919c8a0fecd8ae8081b8f))
* **apple:** persist File Provider enumeration snapshots ([dc28896](https://github.com/cedricziel/folio/commit/dc288961135fb67ad241a0f7be3312d37d7ec64a))
* **apple:** persist File Provider enumeration snapshots ([#181](https://github.com/cedricziel/folio/issues/181)) ([1a5dc83](https://github.com/cedricziel/folio/commit/1a5dc83e0ea45cf338b5ff549587f6a31274431f))
* **apple:** report actionable File Provider download errors ([1a46a2c](https://github.com/cedricziel/folio/commit/1a46a2cae092657fc2099b116d9ae0965c43ce5d))
* **apple:** report actionable File Provider download errors ([#184](https://github.com/cedricziel/folio/issues/184)) ([d1cab5a](https://github.com/cedricziel/folio/commit/d1cab5a386c5018aaa7541cfb33bd3cc614416b5))
* **apple:** return uploaded File Provider items before processing ([8f7fde8](https://github.com/cedricziel/folio/commit/8f7fde81c21e571ce14a9873bf0b380f02e0ca97))
* **apple:** return uploaded File Provider items before processing ([#180](https://github.com/cedricziel/folio/issues/180)) ([4abb936](https://github.com/cedricziel/folio/commit/4abb936a7af4f3a6151d0aff98e1327e0c8e3615))

## [0.3.1](https://github.com/cedricziel/folio/compare/v0.3.0...v0.3.1) (2026-11-02)

### Fixed

- Preserve document loading across navigation in the Apple app. ([#112](https://github.com/cedricziel/folio/pull/112))
- Prevent the macOS app from crashing when login completes. ([#114](https://github.com/cedricziel/folio/pull/114))

## [0.3.0](https://github.com/cedricziel/folio/compare/v0.2.0...v0.3.0) (2026-11-02)


### Features

* **auth:** add TOTP two-factor and passkeys ([#80](https://github.com/cedricziel/folio/issues/80)) ([5f2a102](https://github.com/cedricziel/folio/commit/5f2a102d22cc06043f5a74b6c6dd479fc10abbfe))
* **events:** persist events in a transactional outbox ([#86](https://github.com/cedricziel/folio/issues/86)) ([98c455b](https://github.com/cedricziel/folio/commit/98c455b88ea94bc6ab4bd29a0a94efbe92987307))
* **settings:** add an mcp.enabled toggle to /settings ([44c015f](https://github.com/cedricziel/folio/commit/44c015f72b816e8f64cc36a44cd5d98ee978f321))
* **vaults:** add vault isolation and access-policy foundations ([#78](https://github.com/cedricziel/folio/issues/78)) ([9e3d017](https://github.com/cedricziel/folio/commit/9e3d017e03727942a372f6127bca61c83c4855af))
* **web:** show the signed-in user in the sidebar ([#99](https://github.com/cedricziel/folio/issues/99)) ([09462d7](https://github.com/cedricziel/folio/commit/09462d701bcd5a26f36fecdee99f9c7cba241a81))


### Bug Fixes

* **auth:** integrate current crypto and MCP changes ([107bdb8](https://github.com/cedricziel/folio/commit/107bdb8010be44746a3359cb01b8b799fa957ec3))
* **auth:** integrate MFA with current main ([bf204fe](https://github.com/cedricziel/folio/commit/bf204fef451915bf93e225b24d37e939a7031d89))
* **auth:** keep optional passkey autofill quiet ([92b321e](https://github.com/cedricziel/folio/commit/92b321ebad9d7c02dd1066dc004a157c3940b0ae))
* **auth:** make TOTP enrollment updates conditional ([19448d4](https://github.com/cedricziel/folio/commit/19448d4d4b1feadf379ddf7f0422920f3472730b))
* **auth:** report the actual MFA retry delay ([435b4e8](https://github.com/cedricziel/folio/commit/435b4e81f9f1c720ca14618d7d43340a0f1ff1c2))
* **auth:** require fresh proof before passkey enrollment ([5d719c6](https://github.com/cedricziel/folio/commit/5d719c6789389fce955055ddf6bf41d5903880d5))
* **auth:** use current OS random source API ([7dfa39d](https://github.com/cedricziel/folio/commit/7dfa39dc0e02ddec9cc9a61e20e004d55f82c914))
* **auth:** warn when configured secret replaces stored key ([96eeaae](https://github.com/cedricziel/folio/commit/96eeaae0ce68a425409737e2a8d693bf378826d6))
* **config:** redact auth.secret_key in Debug output ([f6a8399](https://github.com/cedricziel/folio/commit/f6a83990da8bfdbf2b6e08668de851e3602783ed))
* **events:** broadcast before running workflows ([4fcd65b](https://github.com/cedricziel/folio/commit/4fcd65b310018b3c540131f3cb4af303ff257271))
* **events:** emit one event per metadata save ([5674108](https://github.com/cedricziel/folio/commit/56741080efd87b0e4ead4f1549aa3d76a26198c6))
* **events:** recover concurrent broadcasts safely ([#109](https://github.com/cedricziel/folio/issues/109)) ([81faf21](https://github.com/cedricziel/folio/commit/81faf211bb3cbee78804c78b28d409507365d0e7))
* **events:** recover overlapping and pending broadcasts ([3734a03](https://github.com/cedricziel/folio/commit/3734a03293fbcd0e5d7ab859cd5fa456f5ac9500))
* **events:** replay events in dispatch order ([9d01b4e](https://github.com/cedricziel/folio/commit/9d01b4e3261f0dfe53e8dab4282056a7923d6be9))
* **infra:** serialize metadata reads with their writes ([4588fd5](https://github.com/cedricziel/folio/commit/4588fd5ef3e63dfc3f9f42e44749fab74a715a50))
* **mcp:** address the MCP review follow-ups ([#107](https://github.com/cedricziel/folio/issues/107)) ([66583c8](https://github.com/cedricziel/folio/commit/66583c808d8b464296d1c79ff120e99c8071b0b3))
* **mcp:** clear historical failures after reprocessing ([929caa9](https://github.com/cedricziel/folio/commit/929caa9111eb453784082df3b17d5a4ac1ec3d0a))
* **mcp:** integrate the transactional outbox ([813c0a2](https://github.com/cedricziel/folio/commit/813c0a27bb5710b63c2a0bf448a26c6b7624327f))
* **mcp:** preserve failures in unrelated processing stages ([ca5cf8f](https://github.com/cedricziel/folio/commit/ca5cf8fa26b353643d291102f60af4032456c5bb))
* **mcp:** preserve failures in unrelated processing stages ([#110](https://github.com/cedricziel/folio/issues/110)) ([1ae557d](https://github.com/cedricziel/folio/commit/1ae557d3f2d40535a18ab170e1664cced272f0bf))
* **vaults:** complete scoped repository integration ([44c2da8](https://github.com/cedricziel/folio/commit/44c2da8ee2470c104367e0ad33d686b6fb965b5a))
* **vaults:** integrate account security page context ([b9dc506](https://github.com/cedricziel/folio/commit/b9dc506ff87b5af0fa4aff414d1bfe5787991ba8))
* **vaults:** integrate durable events and bootstrap access ([9ac88c8](https://github.com/cedricziel/folio/commit/9ac88c81a0fcf53b5ef259e2ce815a6992587be9))
* **vaults:** integrate scoped MCP search ([b52feed](https://github.com/cedricziel/folio/commit/b52feed78b513486b2942aac621cc1728f16c92b))
* **vaults:** pass default vault through existing routes ([8875c7b](https://github.com/cedricziel/folio/commit/8875c7bf7a24a22023cbda18b1910d0785f2ec1c))
* **vaults:** pass vault context to resource rendering ([8702475](https://github.com/cedricziel/folio/commit/87024755cbf12115f5ddfb00c3f74f9676953f0c))
* **vaults:** preserve deletion snapshots across upgrades ([f419678](https://github.com/cedricziel/folio/commit/f419678000524cbb94d77efd3e351178a740c649))
* **vaults:** resolve integration with current main ([c29078e](https://github.com/cedricziel/folio/commit/c29078e60b3d3890ce6c0403cbd542ff082bac19))


### Performance Improvements

* **mcp:** cache the mcp.enabled setting instead of reading it per request ([41f3c2b](https://github.com/cedricziel/folio/commit/41f3c2b3a38d34c6927dd0d0a264d8645881922f))
* **mcp:** search by ids and read the tag table once ([0147fed](https://github.com/cedricziel/folio/commit/0147fed4199df6e9bd966970ac53646c7827c352))

## [0.2.0](https://github.com/cedricziel/folio/compare/v0.1.1...v0.2.0) (2026-11-01)


### Features

* **apple:** link the deployment guide from onboarding ([6b1e5f9](https://github.com/cedricziel/folio/commit/6b1e5f96686af3e97266ca82364ff2c34262fdc3))


### Bug Fixes

* **api:** resolve API and worker backlog issues ([#94](https://github.com/cedricziel/folio/issues/94)) ([f0fc77e](https://github.com/cedricziel/folio/commit/f0fc77e1c1104861ab652cf7020d2cd40213c5af))
* **config:** let the shipped config follow auth for MCP ([70c2337](https://github.com/cedricziel/folio/commit/70c2337d3b6c587532fc24f5b724355fc1e98826))
* **config:** let the shipped config follow auth for MCP ([#96](https://github.com/cedricziel/folio/issues/96)) ([3f90966](https://github.com/cedricziel/folio/commit/3f909660584a87d1f4c51948d0bbf891f369e778))
* **docker:** install ghostscript and allow the PDF coder for the ImageMagick fallback ([18ace36](https://github.com/cedricziel/folio/commit/18ace3657e8fb4f51fc14e9eb4888dee982b2cf2))
* **docker:** make the PDF fallback work in the image ([#98](https://github.com/cedricziel/folio/issues/98)) ([0f5fe7a](https://github.com/cedricziel/folio/commit/0f5fe7a55e2787adbe5581efee523aa58d75b45f))

## [0.1.1](https://github.com/cedricziel/folio/compare/v0.1.0...v0.1.1) (2026-11-01)


### Bug Fixes

* **apple:** take app and build versions from the build settings ([#87](https://github.com/cedricziel/folio/issues/87)) ([42d4819](https://github.com/cedricziel/folio/commit/42d481982e6bc28f2ded0eb525a39c5957864359))

## [0.1.0](https://github.com/cedricziel/folio/compare/v0.1.0-alpha.2...v0.1.0) (2026-11-01)


### Features

* **api:** include tags and filters in the document list API ([#83](https://github.com/cedricziel/folio/issues/83)) ([839115c](https://github.com/cedricziel/folio/commit/839115ceeb2840c4a203bbb4536af98e6276ed3e))
* **api:** include tags and names in documents and filter the list by tag and date ([e29d70d](https://github.com/cedricziel/folio/commit/e29d70dc5fa625e24aa2fdbc9e32ef65fcee1e6e))
* **apple:** read tags from the API and filter documents on the server ([da3a6e3](https://github.com/cedricziel/folio/commit/da3a6e392d854f93427eec5315ae4ff1e70b8867))


### Bug Fixes

* **apple:** declare the File Provider document group ([bcb113b](https://github.com/cedricziel/folio/commit/bcb113b63c0ea48662d4d3dfe5cd1840cd2caacc))
* **apple:** declare the File Provider document group ([#74](https://github.com/cedricziel/folio/issues/74)) ([7253c60](https://github.com/cedricziel/folio/commit/7253c604b1263b4487395a9b2404e4ca51622bd3))
* **apple:** derive build numbers from the UTC build time ([2ce54c5](https://github.com/cedricziel/folio/commit/2ce54c5d9657ef8c859ef7208e4678aa090f39d9))
* **apple:** tell gym the macOS build targets the macosx SDK ([0e0fbfd](https://github.com/cedricziel/folio/commit/0e0fbfdb79161235af694acc06ab6e6020e6ac8b))
* **apple:** tell gym the macOS build targets the macosx SDK ([#75](https://github.com/cedricziel/folio/issues/75)) ([6a90528](https://github.com/cedricziel/folio/commit/6a90528428ba8daaa583a015a5d27678a937e130))
* **apple:** use the commit count as the build number ([52ac2de](https://github.com/cedricziel/folio/commit/52ac2defbe2f3fec60041105bb9f375eefe294ef))
* **apple:** use the commit count as the build number ([#85](https://github.com/cedricziel/folio/issues/85)) ([478a6f5](https://github.com/cedricziel/folio/commit/478a6f5eaae4ecfe1626bd389642061d570c1c80))
* **web:** address the UX review findings ([#77](https://github.com/cedricziel/folio/issues/77)) ([340b3fc](https://github.com/cedricziel/folio/commit/340b3fc81f5f57b3761440f9541dab96b181aeea))
* **web:** neutral generated placeholders, tidy palette dates and list meta ([46157ca](https://github.com/cedricziel/folio/commit/46157caca78d1879bb08db9e915fe85b26e70183))

## [0.1.0-alpha.2](https://github.com/cedricziel/folio/compare/v0.1.0-alpha.1...v0.1.0-alpha.2) (2026-11-01)


### Features

* add a workflow engine with signed webhooks ([#22](https://github.com/cedricziel/folio/issues/22)) ([cf28f10](https://github.com/cedricziel/folio/commit/cf28f10ae532922c4925958944ea6f24fae84902))
* **api:** add /healthz and /readyz probes and a container healthcheck ([#33](https://github.com/cedricziel/folio/issues/33)) ([c145374](https://github.com/cedricziel/folio/commit/c145374fbae9831a780a20ea6023cfc002f38ab4))
* **api:** expose workflows, test deliveries, and runs over the JSON API ([3268765](https://github.com/cedricziel/folio/commit/32687650c1f4d76257fa33e7f4abe3783093eca7))
* **api:** manage ingestion sources in the API and a Sources settings page ([1ab28b8](https://github.com/cedricziel/folio/commit/1ab28b88b9cd73950995718bc4e78573e0a702a8))
* **api:** serve unauthenticated /healthz and /readyz probes ([7574d98](https://github.com/cedricziel/folio/commit/7574d98ac9d079cb3ca93e12e9f15bb69620fe2a))
* **api:** stream downloads and thumbnails from the store and purge objects on delete ([8cd0789](https://github.com/cedricziel/folio/commit/8cd0789579a98f2a4020125167c2a7ebf7d2e7fb))
* **api:** trace and measure HTTP requests with semantic-convention attributes ([61c9371](https://github.com/cedricziel/folio/commit/61c93712f361bcf6bb19f687fca90c984ac05114))
* **app:** add healthcheck subcommand ([80255bc](https://github.com/cedricziel/folio/commit/80255bc2fa898818b5b6df61f838dcea27b7a934))
* **apple:** add App Intents and entities for documents, tags, correspondents and types ([319d1be](https://github.com/cedricziel/folio/commit/319d1be1a9b96b263cf60a49399571723b508b03))
* **apple:** add App Intents for Shortcuts and Siri ([#68](https://github.com/cedricziel/folio/issues/68)) ([7a3e181](https://github.com/cedricziel/folio/commit/7a3e1812168dd29652d642cb018a86bf8b89101e))
* **apple:** add DocumentCatalog for Shortcuts and Siri ([59c346d](https://github.com/cedricziel/folio/commit/59c346d5c6600a6b2ceb4c40e09e08668af2b07e))
* **apple:** add keyboard commands, an inbox scope and intent routing ([bf5ccdf](https://github.com/cedricziel/folio/commit/bf5ccdf166bb49a82c9879985a2e84178ddc9db2))
* **apple:** add removeTag to the Folio service ([1d4366c](https://github.com/cedricziel/folio/commit/1d4366c418c368a7c41b152c2627525f9ceb2ef1))
* **apple:** add share and file provider extensions ([#30](https://github.com/cedricziel/folio/issues/30)) ([a43413f](https://github.com/cedricziel/folio/commit/a43413fe918aec6e713ccdc6133b78f540b294f6))
* **apple:** add share and file provider extensions for iOS and macOS ([8b2914e](https://github.com/cedricziel/folio/commit/8b2914e9c15594c31e2c49c12e88bcb53593a5f6))
* **apple:** declare Siri phrases and index viewed documents in Spotlight ([de1a88c](https://github.com/cedricziel/folio/commit/de1a88c095e666912f61df15f8df7dd7d4685d9a))
* **apple:** scaffold native iOS and macOS app ([#25](https://github.com/cedricziel/folio/issues/25)) ([fb7c124](https://github.com/cedricziel/folio/commit/fb7c1247d488607866907a53133c018ff955ea2c))
* **apple:** sign in with OAuth 2.1 and PKCE ([3e3fa20](https://github.com/cedricziel/folio/commit/3e3fa20e4c068dc4e4b24113f20d3a721065776f))
* **apple:** sign in with OAuth 2.1 and PKCE ([#53](https://github.com/cedricziel/folio/issues/53)) ([3051cb4](https://github.com/cedricziel/folio/commit/3051cb4207877531703dde07e4612c4fe898e53c))
* **app:** serve MCP over HTTP at /mcp and stdio via 'mcp --stdio' ([0616288](https://github.com/cedricziel/folio/commit/0616288b0a96bfc1bf851cf88b267b4007d72db9))
* **app:** start telemetry on boot and flush it on shutdown ([2909ce4](https://github.com/cedricziel/folio/commit/2909ce4eca970cca85ce80edcec3fb03f3585b2a))
* **app:** wire ingestion, record sources on uploads, and show them on documents ([c78f706](https://github.com/cedricziel/folio/commit/c78f7061cba30e89f30ff273c0f8d60aee049640))
* **app:** wire the workflow engine, runner, and public URL setting ([d04cff8](https://github.com/cedricziel/folio/commit/d04cff87e37ddc02500ad3734feee4b336ef9e5e))
* **auth:** add forward auth login with trusted proxies and groups ([#52](https://github.com/cedricziel/folio/issues/52)) ([e161a3d](https://github.com/cedricziel/folio/commit/e161a3dafc39de2373aee2b97ed71b96835af8e3))
* **auth:** add forward auth tests, Postgres store and docs ([3dd5b43](https://github.com/cedricziel/folio/commit/3dd5b4324b75bf5186a47ff475b5ab6a57b42b9c))
* **auth:** add forward auth, external users and groups ([59fa724](https://github.com/cedricziel/folio/commit/59fa724db70bc6b5714c07ddc4f03d1c5628d9c1))
* **auth:** add the OpenID Connect relying party ([963cd59](https://github.com/cedricziel/folio/commit/963cd59cc6148fdf3071ef15d780fcd4666c9de1))
* **auth:** keep the OIDC ID token with the session ([fc3fe8b](https://github.com/cedricziel/folio/commit/fc3fe8b8633dcc9aa24fac82eebb2c993ab3fabd))
* **auth:** link forward-auth accounts by a stable id header when configured ([d3f2584](https://github.com/cedricziel/folio/commit/d3f258470e269ac366a75451dcf77b2bd3bcbba9))
* **auth:** optionally require a shared secret from the forward-auth proxy ([c69a83f](https://github.com/cedricziel/folio/commit/c69a83f2810c309136096b9a25dbaf1dd638cdf0))
* **auth:** require login for the web UI and API (auth.required) ([5100c70](https://github.com/cedricziel/folio/commit/5100c70b32adb2b4fcae5fbd491453a42fc7ff7d))
* **auth:** sign in with OpenID Connect ([12fddec](https://github.com/cedricziel/folio/commit/12fddec1693a25b25456c2ab1c2604dea30b3476))
* **auth:** sign in with OpenID Connect ([#54](https://github.com/cedricziel/folio/issues/54)) ([aecda2e](https://github.com/cedricziel/folio/commit/aecda2e6b9d1af02f952622e5f9ea0673aef0f58))
* **auth:** store in-flight OIDC logins ([93155a8](https://github.com/cedricziel/folio/commit/93155a8bbfbbae21d152823820e9042e26af3aa6))
* **config:** add auth.oidc settings ([1d641c9](https://github.com/cedricziel/folio/commit/1d641c90384b1eb47f161d66c06750f44abf64ad))
* **core:** add library service for assistant-facing archive operations ([f5ea9c5](https://github.com/cedricziel/folio/commit/f5ea9c5bb862360db100ae6689c19252e7705b28))
* **core:** add the DocumentStore port and object key layout ([3f49649](https://github.com/cedricziel/folio/commit/3f49649545ae8afef1bca7f36f1d4083348c1da1))
* **core:** add the workflow engine ([1c2901a](https://github.com/cedricziel/folio/commit/1c2901aa36d87f38654fe0dee071652482982eb3))
* **core:** add workflow domain model and ports ([90b8ac6](https://github.com/cedricziel/folio/commit/90b8ac6fec0bf8b65ad25e9613410427033dba67))
* **core:** emit document lifecycle events from the repository ([5231368](https://github.com/cedricziel/folio/commit/5231368e9de310415d6988ff02979c8b150ae305))
* **core:** model document sources, ingestion sources, and the import pipeline ([9fb897b](https://github.com/cedricziel/folio/commit/9fb897bb199fd2bd2ddad5f2ca56a57eada3459f))
* **db:** add PostgreSQL adapters selected by the database URL scheme ([64d9d6b](https://github.com/cedricziel/folio/commit/64d9d6beef6216c4a0fc67730bb0f525f2ed4130))
* **db:** support PostgreSQL alongside SQLite ([#38](https://github.com/cedricziel/folio/issues/38)) ([c9c95c6](https://github.com/cedricziel/folio/commit/c9c95c68c8ecc43b184a131a0370c87e0365a3cf))
* **e2e:** add Playwright suite for the document lifecycle ([ee096b8](https://github.com/cedricziel/folio/commit/ee096b850b3a60c0ba4995fb1eb6c32189adc5c4))
* **e2e:** add the verify skill and a Playwright e2e suite ([#36](https://github.com/cedricziel/folio/issues/36)) ([1144d24](https://github.com/cedricziel/folio/commit/1144d242344b4726e85a0a7d3a59867e572371e7))
* **infra:** add HealthCheck port and database adapter ([cdfb54b](https://github.com/cedricziel/folio/commit/cdfb54b772928cc36e5fb487fb2224478064acde))
* **infra:** add mcp configuration section ([19f74ee](https://github.com/cedricziel/folio/commit/19f74ee916916345fb7dd195f3d2975555187cc5))
* **infra:** honour tag, text, and date filters when listing documents ([f526ae6](https://github.com/cedricziel/folio/commit/f526ae6096517834669348ec863307d49be45c9c))
* **infra:** import attachments from IMAP mailboxes ([40c54f6](https://github.com/cedricziel/folio/commit/40c54f6a5481c42c8a76ad645b15b7f7d7454bf7))
* **infra:** import files from a watched consume folder ([dd21da5](https://github.com/cedricziel/folio/commit/dd21da594a2067a3a17663d79d64640b3693531f))
* **infra:** load ingestion sources from configuration and build adapters ([6837c3f](https://github.com/cedricziel/folio/commit/6837c3fdf280a12b636eb6d275aa13e3d78202b5))
* **infra:** persist document sources and the ingestion ledger ([9e6e00d](https://github.com/cedricziel/folio/commit/9e6e00d72381b9a91f38b1b85290266023550aa6))
* **infra:** persist workflows and deliver signed webhooks via the job queue ([9393bf0](https://github.com/cedricziel/folio/commit/9393bf0fa53d85611e26fdd5e73e513d3cd66e46))
* **infra:** require every search term to match a document ([c44ec02](https://github.com/cedricziel/folio/commit/c44ec0204874c00f4621cc62765d9de75ed0b729))
* **infra:** trace jobs, AI provider calls and storage operations ([c286dd7](https://github.com/cedricziel/folio/commit/c286dd7a545d06bea5adc77150b6c283002bb0a1))
* ingest documents from a consume folder and IMAP mailboxes ([#45](https://github.com/cedricziel/folio/issues/45)) ([85171c0](https://github.com/cedricziel/folio/commit/85171c0cc453b31939468f262bcca96869b5c182))
* **mcp:** add MCP server crate with archive tools and resources ([84c75ea](https://github.com/cedricziel/folio/commit/84c75ead11c778f6aef6ee0ffdbce9a3c30ab322))
* **mcp:** add MCP server for AI assistants ([#31](https://github.com/cedricziel/folio/issues/31)) ([7c158bf](https://github.com/cedricziel/folio/commit/7c158bf18a9d4642f6f660b490633b0fafc8ded9))
* **pipeline:** pluggable OCR and embedding providers ([#35](https://github.com/cedricziel/folio/issues/35)) ([324e8df](https://github.com/cedricziel/folio/commit/324e8df585a40675fce3e4049fdfdf3f2bf4e4ba))
* **skill:** add a screen tour with screenshots and axe checks to verify ([e2a97a6](https://github.com/cedricziel/folio/commit/e2a97a61b6864de9b1313c6b192c3c9cbe873645))
* **storage:** add a storage port with local and S3 adapters ([#43](https://github.com/cedricziel/folio/issues/43)) ([fba5375](https://github.com/cedricziel/folio/commit/fba5375b06e7367391a7e512ab3234da2e625750))
* **storage:** add local and S3 document stores over object_store ([51d6016](https://github.com/cedricziel/folio/commit/51d601690b10896f590a00a9cd5a7f9880e57102))
* **telemetry:** export traces, metrics and logs with OpenTelemetry ([#47](https://github.com/cedricziel/folio/issues/47)) ([509513e](https://github.com/cedricziel/folio/commit/509513e65c68375824924e2841174f8780bb6ef7))
* **telemetry:** initialise OTLP export from the standard OTEL variables ([bcda36a](https://github.com/cedricziel/folio/commit/bcda36af567ffe23c424b3464a396d429badb78b))
* **verify:** add scripts to run an ephemeral Folio instance ([a3cce68](https://github.com/cedricziel/folio/commit/a3cce68bbd09e025cb33aa342cf6e94149644007))
* **web:** add a workflows page with create, edit, test, and run history ([211af76](https://github.com/cedricziel/folio/commit/211af769cf15f95596a251c4d697e3fbf4838274))
* **web:** add keyboard shortcuts ([#67](https://github.com/cedricziel/folio/issues/67)) ([189e1b8](https://github.com/cedricziel/folio/commit/189e1b8d32b002bff4a2c84c84236213fc6ceb83))
* **web:** add keyboard shortcuts with a help dialog and in-page delete confirm ([98ea0c3](https://github.com/cedricziel/folio/commit/98ea0c37f8a834c9e738eeab23473670e8b1ee52))
* **web:** reskin the web UI with the Folio design system and ship it as a PWA ([#34](https://github.com/cedricziel/folio/issues/34)) ([988022e](https://github.com/cedricziel/folio/commit/988022ec0fd64942912ada11e6bb84d375a82e8e))


### Bug Fixes

* **api:** mask webhook header values, hide URL credentials, and use axum 0.8 routes ([d685906](https://github.com/cedricziel/folio/commit/d685906348efcea45831fbcbfd34415b2c42404f))
* **api:** serve uploaded files with nosniff, a sandbox CSP and attachment for active types ([7e76361](https://github.com/cedricziel/folio/commit/7e7636132ea799deb2ae2642d12f598e7c491229)), closes [#48](https://github.com/cedricziel/folio/issues/48)
* **apple:** add the app icon and export macOS builds as pkg ([#69](https://github.com/cedricziel/folio/issues/69)) ([92aa948](https://github.com/cedricziel/folio/commit/92aa948a07b06cbb733b5754ae40ddbf251afb47))
* **apple:** add the app icon generated from the design mark ([171d1dd](https://github.com/cedricziel/folio/commit/171d1dd9c0682dd445a9ff715cdc4312e3f9d361))
* **apple:** export macOS builds as a sandboxed installer pkg ([fcf67dd](https://github.com/cedricziel/folio/commit/fcf67ddd2f0f29090305f5a1e9ab4d391bdccfdf))
* **apple:** harden downloads, search state, uploads and file picking ([93bcd6a](https://github.com/cedricziel/folio/commit/93bcd6af0fad3ebfd18b2edd1551746c7fddc94a))
* **apple:** support all iPad orientations for multitasking ([0952631](https://github.com/cedricziel/folio/commit/09526319f7c9bc2799028fe99f90931e643801b7))
* **apple:** support all iPad orientations for multitasking ([#57](https://github.com/cedricziel/folio/issues/57)) ([429b777](https://github.com/cedricziel/folio/commit/429b7778822f0cb7982bc55a2908d467fe5c3fd9))
* **apple:** wire AppIcon into the Folio target ([b540226](https://github.com/cedricziel/folio/commit/b54022694dc4bbfcc6121a1181edbca41f398db7))
* **auth:** add the RFC 9207 iss parameter to authorization responses ([2e68e9c](https://github.com/cedricziel/folio/commit/2e68e9c16ca505acd121897b67d7075f94b085f9))
* **auth:** bind CSRF tokens to the session with an HMAC and use __Host- cookies over https ([8b9ff88](https://github.com/cedricziel/folio/commit/8b9ff888be251c1b27edc061b18bc542351c8d9f))
* **auth:** bound dynamic client registration and purge unused clients periodically ([f10ef6c](https://github.com/cedricziel/folio/commit/f10ef6c7b7c952c8a79b2ea80b8d61f8c47f6efd))
* **auth:** configurable group separator and a warning for catch-all trusted proxies ([44c1a40](https://github.com/cedricziel/folio/commit/44c1a4073d7fdb1c85a60d94fb5db5f12b7d6371))
* **auth:** create the first external user atomically ([bc3a096](https://github.com/cedricziel/folio/commit/bc3a0968f269855bafa0c753f2fa0c1aea495236))
* **auth:** delete the previous session on login ([000d2ff](https://github.com/cedricziel/folio/commit/000d2ff7c5ceeb0310b1c6e0ca3654d13ec45370))
* **auth:** derive issuer and cookie flags from public_url only and require it when exposed ([e203120](https://github.com/cedricziel/folio/commit/e20312023b9e2a89289c8ecc305054a635bb93e9))
* **auth:** enforce documents:read/write scopes on bearer tokens for /api ([4bd7850](https://github.com/cedricziel/folio/commit/4bd78502dc7cc449f90285486a09c0d73bc29006))
* **auth:** forbid framing and caching of login, setup and consent pages ([004984c](https://github.com/cedricziel/folio/commit/004984cf254addd9e30e5599c589d2f42136289c))
* **auth:** group tokens into grants; revoke the family on refresh reuse and revoke ([dc4dd1d](https://github.com/cedricziel/folio/commit/dc4dd1dfe50e40a104ef3cbc5667330d64c4157d))
* **auth:** harden OIDC token validation and discovery ([8612301](https://github.com/cedricziel/folio/commit/86123019f8dc0a3fa8c46eabde49ef5f0718efdb))
* **auth:** harden the authorization server and login ([#55](https://github.com/cedricziel/folio/issues/55)) ([19312ba](https://github.com/cedricziel/folio/commit/19312bab207e28442e907d69253476cf9afc1a75)), closes [#48](https://github.com/cedricziel/folio/issues/48)
* **auth:** ignore forward headers on OAuth, MCP and bearer-token requests ([97e6215](https://github.com/cedricziel/folio/commit/97e621598ef6a91f266aab01cd5fb7078f25a3e6))
* **auth:** ignore forwarded groups unless configured and add role-based admin ([d50b486](https://github.com/cedricziel/folio/commit/d50b48614fce39b2bcb8376ae9244112001de555))
* **auth:** keep a permanent owner that group and role mappings cannot demote ([26ab192](https://github.com/cedricziel/folio/commit/26ab192021861c202d8e34b9bad3d4634bc2e658))
* **auth:** keep PWA assets public, refuse anonymous shares, serve /api resource metadata ([72bb5a9](https://github.com/cedricziel/folio/commit/72bb5a99162015f87c1372bd063db18c06bec407))
* **auth:** let concurrent first forward-auth requests share one account ([03451f7](https://github.com/cedricziel/folio/commit/03451f7941f5e6d65935b5ba120af3ee3752fd60))
* **auth:** make first-user creation atomic on PostgreSQL ([67053e1](https://github.com/cedricziel/folio/commit/67053e17207907762a6b15b50f2445f6bd9a1539))
* **auth:** move the owner migration to 20261101220000 to avoid version clashes ([4b77b2b](https://github.com/cedricziel/folio/commit/4b77b2b9ba977c8cac1bb4165d43e09e99b61b5e))
* **auth:** purge expired auth data in the background ([44e3fef](https://github.com/cedricziel/folio/commit/44e3feff03ce99a9443d5f39019aad291cab84fc))
* **auth:** rate limit OIDC starts, bind the cookie to the host and hint the provider at logout ([469533f](https://github.com/cedricziel/folio/commit/469533f9afb26a3b28efc07976338d9346975c34))
* **auth:** reject cross-origin writes that rely on the session cookie ([926a882](https://github.com/cedricziel/folio/commit/926a88295621d81bb47c1699d372c8b88e5b3bed))
* **auth:** reject requests that repeat a forward identity header ([cd3ea1a](https://github.com/cedricziel/folio/commit/cd3ea1a56a99171a71d8cf34fe0828d574289b8b))
* **auth:** renumber the OIDC migrations after main's ingestion ([0693a2d](https://github.com/cedricziel/folio/commit/0693a2d534c4183371541d4aa550ba6eb07ec41a))
* **auth:** renumber the owner migration past main's ingestion one and satisfy newer clippy ([7421ed2](https://github.com/cedricziel/folio/commit/7421ed27cd2c4358bffa61053783ee47593ddaf3))
* **auth:** require a one-time setup token while no user exists ([25ac050](https://github.com/cedricziel/folio/commit/25ac05011b8edc24bd29e347eb252b32f46842c0))
* **auth:** serialise external group syncs per user ([0f27067](https://github.com/cedricziel/folio/commit/0f27067d82f36d64640cf0f81275d6174e8bc6db))
* **auth:** shorter, reused and revocable forward-auth sessions ([293fe2f](https://github.com/cedricziel/folio/commit/293fe2f0df222d94e5baaf1bdb67d8c5ee56bee4))
* **auth:** strip every forward identity header from untrusted peers ([5271c46](https://github.com/cedricziel/folio/commit/5271c4638f14a077bb4067ccc8ea4e03fb2d1a0c))
* **auth:** throttle failed logins, cap password length and concurrent hashing ([712c6b8](https://github.com/cedricziel/folio/commit/712c6b8064b6d19562a6bec0904cc245cb643090))
* **config:** read nested settings from double-underscore env vars ([685f920](https://github.com/cedricziel/folio/commit/685f9200aa32036adcc9d58cce68915ffe0d0b13))
* **config:** read nested settings from double-underscore env vars ([#26](https://github.com/cedricziel/folio/issues/26)) ([b6f24ab](https://github.com/cedricziel/folio/commit/b6f24abcd989934ac719ba2242aae1fb57afa774))
* **db:** drop duplicate health module declaration after rebase ([551cf93](https://github.com/cedricziel/folio/commit/551cf9320e9f6b3fcf64cec37e69fc862e55d5a7))
* **db:** give the OAuth grants migration a unique version ([72c1285](https://github.com/cedricziel/folio/commit/72c1285e437f9a8cc0fa96fb7666878daad9f557))
* **infra:** dedupe once-per-document runs with a unique index ([b7488dd](https://github.com/cedricziel/folio/commit/b7488dd43da2f920e3404f7524d0a720e1735415))
* **mcp:** disable the endpoint by default and warn when it is enabled ([cf44377](https://github.com/cedricziel/folio/commit/cf44377a0659f9d696f8b6e5854f0b65b3a0f8c0))
* **mcp:** rank exact matches first, validate tag names before writing, and report server identity ([8502fe2](https://github.com/cedricziel/folio/commit/8502fe2716c5596cd877dfacf2f78076307a326f))
* **pipeline:** adapt to sqlx 0.9 and clippy, simplify test outcome template ([02a3687](https://github.com/cedricziel/folio/commit/02a36875f8978d0b40e2e41163e35d6b86ca7476))
* **search:** fall back to text matching and drive the badge from stage status ([21a80da](https://github.com/cedricziel/folio/commit/21a80da594993fabbe7fa483265d872e8e7b2ef3))
* **skill:** poll page_count and export VERIFY_DIR ([034c89c](https://github.com/cedricziel/folio/commit/034c89c47277e15164ddd528d350b64e89908e53))
* **web:** call macros with the askama 0.16 syntax ([4be80a8](https://github.com/cedricziel/folio/commit/4be80a8f1dd3344872b29309cd9b1db90ff4e1f2))

## [0.1.0-alpha.1](https://github.com/cedricziel/folio/compare/v0.1.0...v0.1.0-alpha.1) (2026-11-01)


### Features

* add background job queue and document thumbnails ([697dba9](https://github.com/cedricziel/folio/commit/697dba917386ee01ece30ed67f1898b9f7fae8f5))
* add command palette with ⌘K shortcut ([b47d570](https://github.com/cedricziel/folio/commit/b47d570aec6099ed47761cb66768cf70d928ec9d))
* add database-stored settings with AI configuration UI ([32358d5](https://github.com/cedricziel/folio/commit/32358d57f041994edc18849e04e1627e7e312ec8))
* add document metadata management with correspondents, types, and tags ([492d4bc](https://github.com/cedricziel/folio/commit/492d4bc7fbc33058cb27a9b026c3d4bc9a7f6d4f))
* add drag-and-drop upload and livereload support ([8b00a8b](https://github.com/cedricziel/folio/commit/8b00a8b8760c611f2dbdbcf1aed25e0718b7f49f))
* add dynamic AI services that read from database settings ([c88e2ee](https://github.com/cedricziel/folio/commit/c88e2ee13eff40ee37d7f6edec5e5f9842798900))
* add full-page document view with editorial design ([2b661c5](https://github.com/cedricziel/folio/commit/2b661c5830d825e6b6ab8f1089cfcd730cda11bc))
* add live search with debouncing ([8286d79](https://github.com/cedricziel/folio/commit/8286d79145d070e2f3b9926263514300e7a4346e))
* add multi-page document viewing and reprocess button ([ac7f1f3](https://github.com/cedricziel/folio/commit/ac7f1f3991eb53aa613bffe583624de3e364c667))
* add SSE for real-time document updates ([85fa8f4](https://github.com/cedricziel/folio/commit/85fa8f4c93bf8b42ce9493a712d605f9d5f72c63))
* **api:** publish OpenAPI spec for the JSON API ([6dca93c](https://github.com/cedricziel/folio/commit/6dca93cc3aefa409f6de4d4bc7e7ba948e9ce49a))
* bootstrap folio document management system ([2ee8ab9](https://github.com/cedricziel/folio/commit/2ee8ab97e752f116464e277c2d565c68b12eafbf))
* **core:** derive ToSchema on API-facing types behind an openapi feature ([892660b](https://github.com/cedricziel/folio/commit/892660b84387038db1235025219aba6708428ec3))
* **design:** add Folio design tokens and component styles ([aadebd4](https://github.com/cedricziel/folio/commit/aadebd406dc5ad8a116050dc2d1915fb8cd9533a))
* improve UX with layout redesign and self-repair mechanism ([7f170a7](https://github.com/cedricziel/folio/commit/7f170a737847b41018803ee43b1b8430cf498010))
* increase PDF OCR resolution to 300 DPI for better text extraction ([9609588](https://github.com/cedricziel/folio/commit/9609588d0f2a096970c5d5d4e970d5ac933ca05c))


### Bug Fixes

* **api:** clear tag color when color is null ([237260b](https://github.com/cedricziel/folio/commit/237260b0a052d080ad647cd14aea71ad2fcc109e))
* **api:** point the spec drift message at the right command ([c9448ba](https://github.com/cedricziel/folio/commit/c9448ba7c2aa09eebcc9de93ff8e6040f189123a))
* **api:** use axum 0.7 path syntax for id routes ([f2d50d2](https://github.com/cedricziel/folio/commit/f2d50d25e8914d9bbfade60e6f5b3a66bb02c40c))
* **api:** use axum 0.8 path syntax for id routes ([5f5883a](https://github.com/cedricziel/folio/commit/5f5883ace2ca5b66a42f9eb9b97087a0b7cf0942))
* convert PDFs to images before OCR ([a99298c](https://github.com/cedricziel/folio/commit/a99298c1de51d58464f59ad1c3fd6074d97473af))
* handle pdftoppm zero-padded output filenames ([cd9065f](https://github.com/cedricziel/folio/commit/cd9065fb0b4d933f4ee04bdb48717491487bdf0e))
