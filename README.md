# 中文网文创作与校对 · novel-writing-cn

写到第 12 章，渡工手里还剩几张船票？他亲眼见过旧印，还是只凭印泥猜的？借助逐章登记的剧情账本，写之前能调出当时的状态，改之后能检查有没有改掉数字、漏掉否定词。

这套 Skill 也能帮你设计人物、排卷纲、写正文和审稿。三个 Python 脚本只读本地文件，不联网，不自动改写书稿。

## 安装与使用

将 [novel-writing-cn](skills/novel-writing-cn/) 整个目录放入 `~/.agents/skills/`，保留子目录。已有同名技能时先比较版本。以下是 Skills CLI 的安装命令。

```sh
npx skills add starCarlos/novel-writing-cn --skill novel-writing-cn
```

可以在支持 Skill 的助手里试试以下请求。

- `$novel-writing-cn 给我一张悬疑开篇章纲，渡工收到了盖着沉江旧印的船票。先别揭开印是谁捞的。`
- `$novel-writing-cn 查一下第二章谁知道旧印的事，分别列出亲见、推断和误信，标明证据。`
- `$novel-writing-cn 对比我给的两稿，列出数字变化和可能改反的句子，不要改文件。`

## 本地试跑

需要 Python 3.9 或更高版本，无第三方依赖。以下从仓库根目录运行，使用[虚构短章](examples/正文/第001章.md)和配套账本。

```sh
S=skills/novel-writing-cn
python3 "$S/scripts/check_chapter.py" examples/正文/第001章.md --book examples --stamp
python3 "$S/scripts/ledger.py" check "$S/assets/账本-示例.json" --dir examples/正文
python3 "$S/scripts/ledger.py" brief "$S/assets/账本-示例.json" 2
python3 -B -m unittest discover -s tests -v
```

短章有 58 个汉字，4 行中有 2 行对白。核账应显示 0 个错误。第 2 章简报会提示剩下 2 张船票、阿渡的判断来自推断、伏笔 F1 本章到期。示例降低了最低字数要求，正式连载可按[写作配置](skills/novel-writing-cn/assets/写作配置.json)调整。

账本依赖登记信息，未记录的矛盾可能漏掉。文风统计适合定位要重读的句子，不能证明作品是否由 AI 写成。脚本输出可能含原文片段，分享前请检查。使用联网助手时，另请注意所用服务对输入材料的处理方式。

## 安装包与许可

[下载 v1.0.0](https://github.com/starCarlos/novel-writing-cn/releases/tag/skill-v1.0.0) 并对照 SHA256SUMS 校验。把 ZIP 解压到新建的 `novel-writing-cn` 文件夹，确认 `novel-writing-cn/SKILL.md` 位于技能目录下。如果已经安装同名技能，请先比较版本。

GitHub 源码和这里提供的 ZIP 使用 [MIT](LICENSE)。ClawHub 单独分发的 `novel-writing-cn` 完整技能包另按 MIT-0 授权。许可仅适用于分发的技能内容，不涉及使用者的材料。
