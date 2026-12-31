# 飞帅的 Elemental 本地版

在仓库根目录操作。日常工作保留在 `jeffery` 分支。个人入口在 `profiles/jeffery/<技能名>/SKILL.md`，只修改需要定制的入口。每个入口通过相对链接读取上游原文、模板和检查器。上游说明变化时人工复核是否适合中文入口。

## 安装与检查

```sh
python3 scripts/link-jeffery.py
python3 scripts/link-jeffery.py --check
```

只链接三个技能，不覆盖其他安装。不使用上游的复制安装脚本，以免替换定制链接。安装后不要移动本仓库或在此工作目录切走个人分支。必要时为主线另开工作区。

## 调用示例

- `$elemental:design-principles` 从最近两次产品取舍中提炼候选原则。先给反例，不写文件。
- `$elemental:project-goals` 给视频制作提速定义验收条件。基线缺失时只列测量方法。
- `$elemental:empirical-research` 判断是否值得为 TasteKit 增加自动打标。先找能否定它的证据，不开发。

## 同步与维护

`origin` 是个人 Fork，`upstream` 是原作者。日常先检查更新。

```sh
git status --short --branch
git fetch upstream main
git fetch origin main
git rev-list --left-right --count origin/main...upstream/main
git diff --stat HEAD...upstream/main -- skills tools scripts
```

个人环境用 Orca 定时同步。仅克隆这个仓库不会启用自动化。上游没有更新时，个人版与主线有提交差异是正常现象。可以用 `git merge-base --is-ancestor upstream/main origin/jeffery` 检查个人版是否已包含上游，退出码 0 表示已包含。

主线只做快进。在独立目录从已发布的个人分支合并上游，保留个人目录与链接安装脚本，检查变更并运行测试。验证通过后再同步远端和本机。遇到冲突、主线分叉、工作区有未保存修改或测试失败时，保留现场并报告。不要强推、改写历史或顺带发布本地修改。

```sh
python3 scripts/link-jeffery.py --check
python3 scripts/validate.py
python3 scripts/test_elemental.py
python3 scripts/test_evals.py
python3 tools/elemental.py check examples/photo-backup-app --strict --as-of 2026-02-01
```

上游格式测试覆盖原版。修改中文入口时另用 Codex 的 skill-creator 校验三个目录并刷新技能发现列表，确认路径均指向个人版。检查通过不代表真实任务表现已验证。
