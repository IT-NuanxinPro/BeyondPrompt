# 更新记录 · Changelog

[简体中文](README.md) · [English](README.en.md)

## [v6.2.0](release/v6.2.0.md)

- 新增四个独立 Skill。项目架构分析追踪依赖，代码审查定位变更，故障诊断统计对照试验，性能优化核验配对数据。
- 保持需求助手与默认安装行为不变。提供五个独立包和全套包。新增从独立 ZIP 运行工具的测试。
- Four standalone skills cover architecture, review, troubleshooting and performance. Each ships with its own utility and guide.
- The default core is unchanged. Five individual packages and one bundle are available. New tests exercise helpers from isolated ZIPs.

## [v6.1.0](release/v6.1.0.md)

- 保留需求助手统一入口。独立 Skill 可按目录选装、组合安装、分别打包。当前仅发布 spec-helper。
- 新增安装诊断、已知版本备份升级与回滚。修复取消的任务仍传递后续验收失效的问题。
- Keep one workflow in spec-helper. The catalog supports optional skills, batch installs and individual packages. Only spec-helper ships today.
- Inspect, upgrade and restore recognized installs. Retired tasks no longer propagate subsequent changes.

## [v6.0.0](release/v6.0.0.md)

- 统一为 `$spec-helper`，访谈、改写和只读验收按需加载。新增最小试跑与优化对照。已授权修复时，复现失败、补工程约束并复测。
- 修复阻塞原因丢失、验收失败证据相互覆盖、Python 3.9 安装帮助报错及 macOS 路径测试误报。
- One skill now covers interviews, rewriting, verification, prototypes and measured optimization. Authorized repairs include a reproduction, a safeguard and a rerun.
- Fixed lost blockers and overwritten failure evidence, Python 3.9 installer help and macOS path checks.

## [v5.1.0](release/v5.1.0.md)

- 新增独立的需求访谈、提示词改写和只读验收。保留原需求助手与项目记录格式。
- 支持按名称、选择多项或安装全部。四个单独 ZIP 与全套包共用校验清单。
- Three standalone specialists join the unchanged core. Select skills by name or install the bundle. The installer checks conflicts before copying.

## 项目更名 · Project rename

- 项目更名为 **BeyondPrompt**。安装链接已更新，`$spec-helper`、现有项目记录和 v5.0.0 安装包保持不变。
- The project is now **BeyondPrompt**. Install links have changed. The skill ID, project logs and v5.0.0 archive remain unchanged.

## v5.0.0

[版本说明 / Release notes](release/v5.0.0.md)

- 沿用需求助手现有版本号，首次整理为面向 GitHub 的可安装发行包。
- 支持项目只读扫描、任务依赖、修订历史、验收失效与项目内复盘。
- 新增双语文档、客户端目录安装工具和可复现的变更示例。
- First packaged version of the existing skill. Includes project inspection, dependent tasks, tracked changes, invalidated checks, local lessons, bilingual guides and a reproducible example.
