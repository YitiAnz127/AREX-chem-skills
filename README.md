# AREX 化学与化工仓库目录

[完整清单](arex-chem-pharma-500.md) 收录 500 个仓库。每行给出上游 GitHub 地址、收录时的星标数、项目简介和初步封装判断。另有 57 份源码快照可在本仓库内浏览。

## 按领域查找

| 领域 | 仓库数 |
| --- | ---: |
| [药物发现](arex-chem-pharma-500.md#drugdiscovery) | 99 |
| [量子化学](arex-chem-pharma-500.md#quantumchem) | 111 |
| [化学信息学](arex-chem-pharma-500.md#cheminformatics) | 94 |
| [材料信息学](arex-chem-pharma-500.md#materials) | 52 |
| [化学工程](arex-chem-pharma-500.md#chemeng) | 44 |
| [分子模拟](arex-chem-pharma-500.md#molecularsim) | 46 |
| [制药 / ADMET](arex-chem-pharma-500.md#pharmaadmet) | 36 |
| [蛋白质–配体](arex-chem-pharma-500.md#proteinligand) | 18 |

## 源码快照

| 目录 | 内容 | 项目数 |
| --- | --- | ---: |
| [a-libs](a-libs/) | 核心库的源码、文档与示例 | 20 |
| [s-mcp](s-mcp/) | MCP 服务及相关工具 | 26 |
| [s-skills](s-skills/) | 上游技能集合 | 11 |

[分档来源清单](AREX-Skill_S-A分类仓库下载清单.md) 列出这批快照对应的上游地址。[项目结构分析](AREX-Skill结构分析.md) 记录了 AREX-Skill 的设计，可用于理解筛选背景。

## 在本地阅读

只读目录时，可使用 Git 的稀疏检出。以下命令先取根目录文档，再读取热物性库 `thermo` 的说明。

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/YitiAnz127/AREX-chem-skills.git
cd AREX-chem-skills
git show HEAD:a-libs/thermo/README.rst
```

## 更新清单

仓库条目统一维护在 [arex-chem-pharma-500.md](arex-chem-pharma-500.md)。修改后，在根目录用 Python 3 运行以下命令，核对重复条目、上游链接格式、封装标记，以及首页各领域的链接和数量。

```sh
python check_catalog.py
```

## 许可

本仓库根目录附有 [MIT 许可证](LICENSE)。第三方源码、模型与数据的使用和再分发条件请核对其上游许可证。
