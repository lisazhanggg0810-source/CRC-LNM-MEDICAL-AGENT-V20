# CRC-LNM Medical Agent 1.0.20 GitHub 上传操作记录

操作日期：2026-08-08（Asia/Shanghai）

## 1. 发布策略

为避免 1.0.20 的版本断言、测试和工作流变更影响原 `CRC-LNM-MEDICAL-AGENT` 仓库中的 1.0.19 测试基线，本次没有覆盖原仓库，而是新建独立公开仓库：

- 仓库：`lisazhanggg0810-source/CRC-LNM-MEDICAL-AGENT-V20`
- 地址：<https://github.com/lisazhanggg0810-source/CRC-LNM-MEDICAL-AGENT-V20>
- 默认分支：`main`
- 版本标签：`v1.0.20`

原 1.0.19 仓库没有收到任何 push、tag 或 release 修改。

## 2. 上传前状态

- 1.0.20 原始发布提交：`d5d4ffb18a003ec590c700fb041f0c8387612bfd`
- 提交说明：`release: publish CRC-LNM Medical Agent 1.0.20`
- PyPI：<https://pypi.org/project/crc-lnm-medical-agent/1.0.20/>
- 自动测试：`83 passed, 5 skipped`
- 本地 STDIO 六工具串联：通过
- 从 PyPI 重新安装后的六工具串联：通过

## 3. 实际执行的 GitHub 操作

### 3.1 新建仓库

通过已登录的 GitHub 网页会话创建公开仓库 `CRC-LNM-MEDICAL-AGENT-V20`，初始状态为空仓库。

### 3.2 首次从原工作树推送

在原发布工作树中添加独立 remote：

```text
v20  https://github.com/lisazhanggg0810-source/CRC-LNM-MEDICAL-AGENT-V20.git
```

建立本地注释标签 `v1.0.20`，随后尝试推送 `HEAD:main` 和标签。GitHub 拒收，错误为：

```text
remote: fatal: did not receive expected object 246b200c1174a37cb16ced64cca4710ee958a7b7
error: remote unpack failed: index-pack failed
```

检查确认原工作树复用了旧 partial-clone 对象库。执行了只读对象补齐、`git fsck --full`、`--no-thin` 以及关闭 pack 对象复用的重试；源码与当前提交本身均完整，但旧对象库仍生成了依赖无关悬空对象的传输包。

### 3.3 建立隔离发布工作副本

为彻底避免旧仓库历史对象污染，新建独立发布工作副本：

```text
C:\Users\64666\Documents\体后\crc-lnm-medical-agent-v20-publish
```

只复制原提交中由 Git 跟踪的文件，不复制 `.git` 历史、不复制 1.0.19 备份、临时 smoke 文件或本地未跟踪文件，然后初始化新的 `main` 分支。

### 3.4 Windows tar 管道异常与修正

第一次使用 `git archive` 通过 PowerShell 管道导出时，Windows 对二进制 tar 流进行了转换，命令报告 `Damaged tar archive (bad header checksum)`，根提交 `38c9861098f855a8bb5c1cf5932144c33e7b5989` 只包含 3 个文档文件。

线上核对后立即修正：逐个复制 `git ls-files` 返回的全部受控文件，提交完整源码，并将标签重新指向完整快照。未把不完整提交作为最终版本标签。

## 4. 最终 Git 状态

- 完整源码快照提交：`33a95fbfc8c067f8cc0dcccbe09f7238637029ad`
- 完整源码树文件数：`310`
- 远端 `main` 当时指向：`33a95fbfc8c067f8cc0dcccbe09f7238637029ad`
- 注释标签对象：`95cb04f0bb7c76a437623b70ca7ae61c52f8b9e7`
- 标签 `v1.0.20^{}` 指向：`33a95fbfc8c067f8cc0dcccbe09f7238637029ad`

核对命令：

```powershell
git ls-tree -r --name-only HEAD
git ls-remote --heads --tags origin
```

最终远端引用核对结果：

```text
33a95fbfc8c067f8cc0dcccbe09f7238637029ad  refs/heads/main
95cb04f0bb7c76a437623b70ca7ae61c52f8b9e7  refs/tags/v1.0.20
33a95fbfc8c067f8cc0dcccbe09f7238637029ad  refs/tags/v1.0.20^{}
```

## 5. 明确保留在本地、未上传的文件

以下原工作树未跟踪内容没有进入 V20 仓库：

- `crc-lnm-medical-agent-1.0.19-source.zip.backup`
- `dist-1.0.19-backup/`
- `release_1.0.19_pypi_publish_review.md`
- `reports/lightweight_cross_platform_gate/smoke_01.json` 至 `smoke_06.json`
- `reports/lightweight_cross_platform_gate/smoke_full.json`

1.0.20 的 wheel、sdist 和源码 zip 作为 GitHub Release 附件单独上传，不纳入 Git 源码树。

## 6. 结论

1.0.20 已通过独立仓库与 1.0.19 测试基线隔离。V20 仓库的 `main` 包含完整受控源码，`v1.0.20` 锁定完整代码快照；所有异常、重试和修正均记录在本文档中。

## 7. GitHub Release 发布与最终核对

通过 GitHub Release 页面选择已有标签 `v1.0.20`，填写发布标题和说明，并上传以下 3 个本地正式构建附件：

- `crc_lnm_medical_agent-1.0.20-py3-none-any.whl`
- `crc_lnm_medical_agent-1.0.20.tar.gz`
- `crc-lnm-medical-agent-1.0.20-source.zip`

Release 已发布为 Latest：

<https://github.com/lisazhanggg0810-source/CRC-LNM-MEDICAL-AGENT-V20/releases/tag/v1.0.20>

GitHub 页面显示标签指向完整源码提交 `33a95fbfc8c067f8cc0dcccbe09f7238637029ad`。附件最终核对：

```text
crc_lnm_medical_agent-1.0.20-py3-none-any.whl
sha256:d5cbf0ce541e89b2ee71e2923d3a22cde9f5713df8b994c2237e48f9e5fff452

crc_lnm_medical_agent-1.0.20.tar.gz
sha256:bcd479e5af71b7e06346fc8809322fd863821137b8f0aa3cc5902ed1306531b4

crc-lnm-medical-agent-1.0.20-source.zip
sha256:240840e6e22019f07aa5c9b6fe1c5f358c412f09ec9245c6bf3196a86806c89f
```

以上 SHA256 与上传前本地正式产物完全一致。GitHub 另外自动提供标签源码的 zip 和 tar.gz，因此 Release 页面共显示 5 个 Assets。
