# 00 · 归档完整性清单

`references/upstream/` 下 56 个文件，逐字节原样归档。下表每行为 `<sha256>  <bytes>  <相对技能根目录的路径>`，由复制后立即计算，用于日后校验归档未被改动。

上游快照：`blader/humanizer@a32f244` · `hardikpandya/stop-slop@8da1f03` · `op7418/Humanizer-zh@f4518a8` · `larashero3-dotcom/lieflat-less-ai-tone@fe77df0`。

本清单只覆盖**第一批 4 源 56 个文件**；第二批 9 源 8667 个文件的清单见 `references/02-manifest-academic.md`，两批合计 **8723** 个归档文件。

校验方法见 `SKILL.md` §7 的 Python 片段（在技能根目录执行，输出 `checked: 56 mismatch: 0` 即完好）。

```text
526628a00f86ef02d9c6d49d96c33da4982520df8df4e60126f588de5288a589  539  references/upstream/humanizer/.claude-plugin/marketplace.json
f585d57d3a010b9ce58fe92b56ade33b70efd9aa6b8f5cdc66b20329fc06776d  462  references/upstream/humanizer/.claude-plugin/plugin.json
08636a89c76e3e2108d0780f2162daa692ecdb41678dce70f013c5f78220e472  400  references/upstream/humanizer/.cursor-plugin/plugin.json
eb8e9726c1e7be3e997ebbf7427a1ad0c483fd540e0add83d942aaae5037c649  401  references/upstream/humanizer/.github/ISSUE_TEMPLATE/config.yml
78f5aca80684de5c0269918249ce360779c2ae565ca887ead75681e9cc40ee6f  705  references/upstream/humanizer/.github/ISSUE_TEMPLATE/new-pattern.yml
a063eb30061d4e7d97849ec77c63948dc7a5eb3be997809fc74cf03806e5e37f  1330  references/upstream/humanizer/.github/ISSUE_TEMPLATE/rewrite-problem.yml
067f32a16cd1fa9038c9214650992a6910aa0b04bca8f1e16d5f43b330c3ee83  844  references/upstream/humanizer/.github/workflows/validate.yml
c9b7e09ec7ab080a7bf0887724590a907dfaace3187a4b7f4ac2aba5136b19a1  3671  references/upstream/humanizer/AGENTS.upstream.md
20eef6830e3b175d810f71f9fb30e15041ef8ff506d0d98425399faa0d51ceef  8918  references/upstream/humanizer/CHANGELOG.md
caa1be9cba41c1afb88fe730ab1a4e04728295ea5b29ac2ee9f003a4ffbe3a77  1087  references/upstream/humanizer/LICENSE
05bef4cdd28566b7be58f4fb4c748c914c55cd5e881bf01d4fd2609acff06713  14022  references/upstream/humanizer/README.md
e32d1aa54b2230bd355f2f16bcc9c5afbc8c74bfe227cad55dd686cff0206e5d  34132  references/upstream/humanizer/SKILL.md
d9ca04edb13bf6d7096e3b9127615e010d0c864652db2b6a080252fe5d00a08f  205  references/upstream/humanizer/agents/openai.yaml
b37a598c3cdc2f25b40c3822210b2f5c0f8755308820b548b20d2030742268ab  289  references/upstream/humanizer/package.json
134ef06f92dd58efdc0c9155c12f4b5673183c40757fc2357a41cc3e9200acdb  6005  references/upstream/humanizer/scripts/validate-package.py
4dda5f726df938227a4517a163ef0d4e8a2225c32aed1f40082956323f22051b  919  references/upstream/stop-slop/CHANGELOG.md
925f992b0633c0ec4c8dacd9f424b062f3cf8574ccf5a7c3bd4a31bd02c730e6  1091  references/upstream/stop-slop/LICENSE
78a10417a62a43d3b179432b6e50409f178f30d6a37f69a599e435f1d6ff6459  1956  references/upstream/stop-slop/README.md
c19e33a1b83aab5078e1d5895cdfd232e87199414212db952dceeaa276b91470  2697  references/upstream/stop-slop/SKILL.md
7dc0953c9fb23432b66bdae3ef593ce52dc0515581dad0c20ce199d20269fcbf  1745  references/upstream/stop-slop/references/examples.md
46bd34d83d764e24225de4ae96118687e310a91febcb03bddfbfa1a2087c8917  3043  references/upstream/stop-slop/references/phrases.md
729f44a9c76480b5e10eb106b8772af9a9e630d30a20e1f3b32f0fdf934587f9  5389  references/upstream/stop-slop/references/structures.md
7edc3f595d633b73513f9a1e35131efff6f8d51d9ab642f53ea5d6c8a65723f5  137  references/upstream/humanizer-zh/.gitignore
050d24b10e1d95b28ad89833e4e174d6d5dda83266b7e4a6ca224e4495b632ef  1497  references/upstream/humanizer-zh/CHANGELOG.md
4a02596d4fbad0e71215c7ce107fb13056ee2ad1f02a8ca778399c356fa04843  1084  references/upstream/humanizer-zh/LICENSE
c35775bf108f593b3d3a2b1553d0dc9c922e9ba647bfba1ca034c9e9112d4583  6600  references/upstream/humanizer-zh/README.md
dc87c4a46ba0ac587db9328cfd532fab6984884d2f3e288051ada1141c337c0d  20935  references/upstream/humanizer-zh/SKILL.md
8e5e45cf9375d65717ccf0df9e74f5caaa567fc39f36ad9cdd4cc6e26a380cda  2329  references/upstream/humanizer-zh/tests/README.md
3cb789c337aa13674ac46d90d3cf6ef9f2d4be8507ed1b9b3ec7b8bdd07ce3dc  1409  references/upstream/humanizer-zh/tests/check_structure.py
4dc7a7b194a403bbc54b06722e928923c3f66135f09527fbda34b44296e34263  5389  references/upstream/humanizer-zh/tests/fixtures/cases.json
3b55044f6ce249dbd96ddad4b09823b6aa8b8aff548717a449bc02f395059b3c  885  references/upstream/humanizer-zh/tests/fixtures/structure.md
257e3b9d729f7d06eb1069294d7beba91312f43c5e58dbbf41ff24dfa34a7827  162  references/upstream/lieflat-less-ai-tone/.gitignore
ab44997d6fc799f37753e6d98f6ffeb6f4656bf899c25c9313ea2b72f728ef78  7028  references/upstream/lieflat-less-ai-tone/DETECT.md
6272af89625f8e9d632e4ca614ee599aeea300fda0b03e50386d9bbbf4ea876c  1785  references/upstream/lieflat-less-ai-tone/LICENSE
454fca27572e6dbeeffd79bc21bc0387797ae85686ebcbf0a2872c588dc9788e  6012  references/upstream/lieflat-less-ai-tone/README.en.md
1b83e49691aa7546d507bb6c4803d14402c27e54c3fdf52dc28bc6b1d0d22a94  19166  references/upstream/lieflat-less-ai-tone/README.md
2f89c4786c44df74a6d120cf5365747d7eef90727b74090e3437e6a2e33e581c  25643  references/upstream/lieflat-less-ai-tone/RESEARCH.en.md
4778a37b8ea1959e5b54e877854a527b1b3d2f20acb456f6872e06d2a4860d2d  25334  references/upstream/lieflat-less-ai-tone/RESEARCH.md
08ecab4154ea13dac803893720a9fb1d39fbc31452bb5405effd2370f0b7f059  28513  references/upstream/lieflat-less-ai-tone/SKILL.md
bad36d3d634941287315bb2efd35aefba36a4814a28d94ccd2ee3bb51102c69e  1526380  references/upstream/lieflat-less-ai-tone/assets/less-ai-tone-hero-en.png
c23d2326acc3dac2bcbbafccbdef349443fc9a1264282c92288fa54dc122badf  1541148  references/upstream/lieflat-less-ai-tone/assets/less-ai-tone-hero-zh.png
aad3a5c1a26688187b1cd1d38e352f4135da2c45a1c8c0c40687684712fb8d23  9648  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/00-原稿.md
4ebdc4a1baa4cb70fc1b19dbb2648f0ee7e35d9902ac7e0c91f3b26abac9631d  5418  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/01-改前检测与修改建议.md
ce247d91f4f73f5525ce6cc15f64bb8d0bc5931c99bf9d4a5c5ebc08e728b949  9610  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/02-改后全文.md
07dab74ba622849b3c2832e67bad76b0db5f1131eaff758a79c7910c8e54afe0  53590  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/03-左右对照.html
96468eb4bb86e6c7b898dd7d9590278df440b873768ff256a46e9b5960615e7c  1799  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/04-复测结论.md
3be8fa1de09b2170bf8f50c55902e8a3d81d6d968a306beb1d28b8d0e56989c0  1480  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/README.md
1336a951de62b4e65be1837b3d612f611d8cbbd504f6f4934b67818042a1579a  3595  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/数据-改前检测.json
da0077a139ff700ea922ae65f4d2aa2aa558a56b52f64a28c1c93e300466ff8d  2658  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/数据-改后复测.json
082ebe7a8e3d57b8e8afc5685b2ebfaea8b388a2b9359fc9676dcd92b9a3423e  44543  references/upstream/lieflat-less-ai-tone/examples/agent-memory-case/数据-语义判读.json
b8827567ab00ae64df22539f8bd0598c498d77be3b69a1f57d8af2f03648165b  8657  references/upstream/lieflat-less-ai-tone/references/semantic-criteria.md
52f8c493deb26e3f60276050232d6adb5ac7947179283a8dc1f5f1c31dfd441c  4476  references/upstream/lieflat-less-ai-tone/scripts/check-structure.py
498dcf30441b5d92574ec244cd9510fbca8c33874c714ba3700e827a7512022a  4907  references/upstream/lieflat-less-ai-tone/scripts/check-translationese.py
8dc03c4fa58921d2007e97241bc59619979b464d30f5f692af9a43f3685c81ef  6673  references/upstream/lieflat-less-ai-tone/scripts/compare-human-ai.py
9fb0d5583fdcc41e68de4440022b07d8d3e3bb9e3a8549ebc2a65a8d46acc025  25722  references/upstream/lieflat-less-ai-tone/scripts/detect.py
e2b6c199a87e983615818ca43b0187172a299a19c2bfb09b042099652a760516  22527  references/upstream/lieflat-less-ai-tone/scripts/report.py
```
