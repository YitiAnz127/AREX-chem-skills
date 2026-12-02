# AREX 源码快照与上游来源

本表列出三个目录所收录的 57 个上游项目。S 档包括 MCP 工具与现成技能集合，A 档包括供进一步封装的核心库。要浏览全部 500 个候选仓库，请打开[完整清单](arex-chem-pharma-500.md)。

## 一、读取快照与核对上游

本仓库已经保存了这批源码。使用 [README 的稀疏检出命令](README.md#在本地阅读) 即可按需阅读快照。已有本地副本时，可以从仓库根目录查询其中某个目录的文件。这里以热物性库为例。

```sh
git ls-tree --name-only HEAD:a-libs/thermo
```

需要保存本版本收录的全部源码时，可在新的目录执行浅克隆。该操作会下载三个快照目录的内容。

```sh
git clone --depth 1 https://github.com/YitiAnz127/AREX-chem-skills.git AREX-chem-snapshots
```

要比较更新的上游代码，请使用下表的仓库地址，克隆到独立目录。表中的 clone 策略记录收录时计划保留的内容。遇到相近的仓库名时，请核对所有者；例如 `s-mcp/pubchem-mcp-server-cyanheads` 对应 `cyanheads/pubchem-mcp-server`。

## 二、S 档（37 个）—— MCP 工具与技能集合

### 2.1 现成 MCP Server（26 个）→ `s-mcp/`，整仓

| # | 仓库名称 | 链接 | clone 策略 |
|---|----------|------|-----------|
| 1 | cyanheads/pubmed-mcp-server | https://github.com/cyanheads/pubmed-mcp-server | 整仓 |
| 2 | Cicatriiz/healthcare-mcp-public | https://github.com/Cicatriiz/healthcare-mcp-public | 整仓 |
| 3 | patsnap/mcp | https://github.com/patsnap/mcp | 整仓 |
| 4 | cyanheads/clinicaltrialsgov-mcp-server | https://github.com/cyanheads/clinicaltrialsgov-mcp-server | 整仓 |
| 5 | variomeanalytics/bioinformatics-agent-skills | https://github.com/variomeanalytics/bioinformatics-agent-skills | 整仓 |
| 6 | Augmented-Nature/PubChem-MCP-Server | https://github.com/Augmented-Nature/PubChem-MCP-Server | 整仓 |
| 7 | tandemai-inc/rdkit-mcp-server | https://github.com/tandemai-inc/rdkit-mcp-server | 整仓 |
| 8 | PDBeurope/PDBe-MCP-Servers | https://github.com/PDBeurope/PDBe-MCP-Servers | 整仓 |
| 9 | Augmented-Nature/AlphaFold-MCP-Server | https://github.com/Augmented-Nature/AlphaFold-MCP-Server | 整仓 |
| 10 | longevity-genie/gget-mcp | https://github.com/longevity-genie/gget-mcp | 整仓 |
| 11 | AIB001/PRISM | https://github.com/AIB001/PRISM | 整仓 |
| 12 | Augmented-Nature/PDB-MCP-Server | https://github.com/Augmented-Nature/PDB-MCP-Server | 整仓 |
| 13 | biocontext-ai/registry | https://github.com/biocontext-ai/registry | 整仓 |
| 14 | Augmented-Nature/Augmented-Nature-UniProt-MCP-Server | https://github.com/Augmented-Nature/Augmented-Nature-UniProt-MCP-Server | 整仓 |
| 15 | dovas-net/chimeraX-mcp | https://github.com/dovas-net/chimeraX-mcp | 整仓 |
| 16 | nickzren/opentargets-mcp | https://github.com/nickzren/opentargets-mcp | 整仓 |
| 17 | Arielbs/rosetta-mcp-server | https://github.com/Arielbs/rosetta-mcp-server | 整仓 |
| 18 | PhelanShao/xtb-mcp-server | https://github.com/PhelanShao/xtb-mcp-server | 整仓 |
| 19 | chemrich/MCPymol | https://github.com/chemrich/MCPymol | 整仓 |
| 20 | jasonkim8652/protein-design-mcp | https://github.com/jasonkim8652/protein-design-mcp | 整仓 |
| 21 | TakumiY235/uniprot-mcp-server | https://github.com/TakumiY235/uniprot-mcp-server | 整仓 |
| 22 | dogeplusplus/bio-agents-mcp | https://github.com/dogeplusplus/bio-agents-mcp | 整仓 |
| 23 | Augmented-Nature/OpenTargets-MCP-Server | https://github.com/Augmented-Nature/OpenTargets-MCP-Server | 整仓 |
| 24 | openpharma-org/drugbank-mcp-server | https://github.com/openpharma-org/drugbank-mcp-server | 整仓 |
| 25 | qgeng1465/bio-mcp | https://github.com/qgeng1465/bio-mcp | 整仓 |
| 26 | cyanheads/pubchem-mcp-server | https://github.com/cyanheads/pubchem-mcp-server | 整仓 |

### 2.2 现成 Agent-Skills 库（11 个）→ `s-skills/`，只取技能目录

| # | 仓库名称 | 链接 | clone 策略 |
|---|----------|------|-----------|
| 1 | K-Dense-AI/scientific-agent-skills | https://github.com/K-Dense-AI/scientific-agent-skills | 取 `skills/`（自适应，失败回退整仓） |
| 2 | aipoch/medical-research-skills | https://github.com/aipoch/medical-research-skills | 取技能目录（自适应） |
| 3 | ai4s-research/open-science | https://github.com/ai4s-research/open-science | 取技能目录（自适应） |
| 4 | GPTomics/bioSkills | https://github.com/GPTomics/bioSkills | 取技能目录（自适应） |
| 5 | ClawBio/ClawBio | https://github.com/ClawBio/ClawBio | 取技能目录（自适应） |
| 6 | beita6969/ScienceClaw | https://github.com/beita6969/ScienceClaw | 取技能目录（自适应） |
| 7 | jaechang-hits/SciAgent-Skills | https://github.com/jaechang-hits/SciAgent-Skills | 取技能目录（自适应） |
| 8 | K-Dense-AI/science-superpowers | https://github.com/K-Dense-AI/science-superpowers | 取技能目录（自适应） |
| 9 | adaptyvbio/protein-design-skills | https://github.com/adaptyvbio/protein-design-skills | 取技能目录（自适应） |
| 10 | jinzhezenggroup/computational-chemistry-agent-skills | https://github.com/jinzhezenggroup/computational-chemistry-agent-skills | 取技能目录（自适应） |
| 11 | QSong-github/DrugClaw | https://github.com/QSong-github/DrugClaw | 取技能目录（自适应） |

---

## 三、A 档（20 个）—— 核心库，需蒸馏成 skill 图后使用 → `a-libs/`，整仓源码

| # | 仓库名称 | 链接 | clone 策略 |
|---|----------|------|-----------|
| 1 | rdkit/rdkit | https://github.com/rdkit/rdkit | 整仓源码（供蒸馏） |
| 2 | openbabel/openbabel | https://github.com/openbabel/openbabel | 整仓源码 |
| 3 | datamol-io/datamol | https://github.com/datamol-io/datamol | 整仓源码 |
| 4 | openmm/openmm | https://github.com/openmm/openmm | 整仓源码 |
| 5 | MDAnalysis/mdanalysis | https://github.com/MDAnalysis/mdanalysis | 整仓源码 |
| 6 | mdtraj/mdtraj | https://github.com/mdtraj/mdtraj | 整仓源码 |
| 7 | deepmodeling/deepmd-kit | https://github.com/deepmodeling/deepmd-kit | 整仓源码 |
| 8 | pyscf/pyscf | https://github.com/pyscf/pyscf | 整仓源码 |
| 9 | psi4/psi4 | https://github.com/psi4/psi4 | 整仓源码 |
| 10 | gcorso/DiffDock | https://github.com/gcorso/DiffDock | 整仓源码 |
| 11 | gnina/gnina | https://github.com/gnina/gnina | 整仓源码 |
| 12 | MolecularAI/aizynthfinder | https://github.com/MolecularAI/aizynthfinder | 整仓源码 |
| 13 | MolecularAI/REINVENT4 | https://github.com/MolecularAI/REINVENT4 | 整仓源码 |
| 14 | molecularsets/moses | https://github.com/molecularsets/moses | 整仓源码 |
| 15 | deepchem/deepchem | https://github.com/deepchem/deepchem | 整仓源码 |
| 16 | DeepGraphLearning/torchdrug | https://github.com/DeepGraphLearning/torchdrug | 整仓源码 |
| 17 | AstraZeneca/chemicalx | https://github.com/AstraZeneca/chemicalx | 整仓源码 |
| 18 | mims-harvard/TDC | https://github.com/mims-harvard/TDC | 整仓源码 |
| 19 | facebookresearch/esm | https://github.com/facebookresearch/esm | 整仓源码 |
| 20 | CalebBell/thermo | https://github.com/CalebBell/thermo | 整仓源码 |

---

*来源：AREX-Skill 化学、化工、分子与制药领域可封装性普查。链接取自收录时的 GitHub 元数据。*
