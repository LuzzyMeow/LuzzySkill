# 使用 Tabbit 的本地补充说明（非原始技能内容）

> 本文件是在提取 Tabbit 官方技能时**额外添加**的说明，不属于原始技能；原始文件（`SKILL.md`、`agents/`、`references/`、`playbooks/`）保持原样未改动。

## 共用浏览器纪律

Tabbit 驱动的是**用户自己的浏览器**：**你打开的页面，用户在屏幕上直接看得到**，你的导航/点击也发生在用户眼前。所以：

1. **只操作本任务拥有的页面**：`page` / `pages()` 只列出本任务的标签页；要用用户的既有标签页必须先 `create --task NAME` + `tabbit-cli tabs --state available|owned|claimed` 显式获取，未经同意不要获取。
2. **绝不碰用户原有的标签页**：不关闭、不导航、不刷新，避免丢掉用户未保存的输入。
3. **任务完成后关掉自己开的页面**：先 `page.close()` / `tab.close()` 关掉自己建的临时页，再 `tabbit-cli finish --task "任务名"`（**不要加 `--discard`** —— 官方语义里 `--discard` 会关闭所有本任务标签页，包括从用户那里获取的标签页；不带参数的 `finish` 只释放所有权，剩余标签页会保留）。
4. **该留的要留**：登录页、用户要看的结果页、需要用户接管的页面（验证码/支付/提交）保留，并在回复里说明“页面我留着，你看完自己关”。
5. **中断后恢复**用 `resume` / `tabs --task NAME` 找回本任务的组，别新开一堆页面。
6. **关闭前先确认**归属（`pages()` 或 `tabs --task NAME` 中状态为 owned/claimed），无法确认就不要关。

一句话：**自己的页面自己收，用户的页面一根手指都别碰。**

## 相关文档

- 完整公约与示例：`<TOOL_ROOT>\.skills\luzzy-anysearch\references\tabbit.md`
- 项目内自带的完整 Tabbit 技能：`<TOOL_ROOT>\.skills\luzzy-anysearch\vendor\tabbit\`
