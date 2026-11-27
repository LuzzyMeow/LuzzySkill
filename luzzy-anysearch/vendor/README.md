# vendor —— 为什么把 Tabbit 技能整个打包进来

用户的要求是“完整提取 tabbit 的技能，请勿精简，直接提过来”，并且希望这个技能项目**自带依赖**，拷到别的机器上也能用。所以：

- `vendor/tabbit/` 是 Tabbit 官方技能（`<USERPROFILE>\AppData\Local\Tabbit\LocalAgent\skills\tabbit`）的**完整原样拷贝**：62 个文件、1,066,827 字节，未做任何删减或改写。
  内容：`SKILL.md`、`agents/openai.yaml`、`references/{recovery.md,advanced-operations.md}`、`playbooks/`（14 个站点，bilibili 额外含 `webmcp.md`+`webmcp.js`）、`.tabbit-dance-managed` 标记文件。
- **来源与更新**：这是 Tabbit 应用**安装时自带**的官方技能（`.tabbit-dance-managed` 标记 managed），随 Tabbit 应用升级而更新；需要最新版时从 `<USERPROFILE>\AppData\Local\Tabbit\LocalAgent\skills\tabbit` 重新拷贝覆盖本目录，保持逐字节原样，**不要手工改写上游文件**。
- 项目内只有这一份。原先 `<VRCHAT_ROOT>\skills\tabbit\` 的独立拷贝已于 2026-10-16 删除（两份逐文件 SHA256 一致，纯重复），共用浏览器的中文补充说明见同目录 [USAGE-NOTES.zh-CN.md](USAGE-NOTES.zh-CN.md)。

## 使用 vendor/tabbit 前必须知道的一条

Tabbit 驱动的是**用户本人的浏览器**：

- 你打开的页面，**用户能直接看到**；你的点击/导航也发生在用户的屏幕上。
- 只操作本任务拥有的标签页（`page` / `pages()` 只列出本任务的），不要动用户原有的标签页。
- 任务结束后：先关掉自己开的临时页，再 `tabbit-cli finish --task NAME`（不要用 `--discard`，它会连同从用户处获取的标签页一起关掉）。
- 登录页/需要用户接管的页面要保留，并在回复里告诉用户。

完整的公约见 [../references/tabbit.md](../references/tabbit.md#共用浏览器纪律最重要务必遵守)。
