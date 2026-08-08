# CRC-LNM Medical Agent 1.0.20 发布操作记录

## 1. 记录范围

- 发布项目：`crc-lnm-medical-agent`
- 发布版本：`1.0.20`
- 执行日期：2026-08-08
- 执行时区：Asia/Shanghai（UTC+08:00）
- 执行时间段：约 20:11–20:18
- 本地工作目录：`C:\Users\64666\Documents\体后\crc-lnm-medical-agent-1.0.19-publish`
- Git 分支：`codex/fix-modelscope-package-1.0.19`
- Git 远端：`https://github.com/lisazhanggg0810-source/crc-lnm-medical-agent.git`
- PyPI 发布页：<https://pypi.org/project/crc-lnm-medical-agent/1.0.20/>

本记录只写入命令类别、非敏感参数、结果、产物和异常处理。未读取、显示或保存 PyPI 令牌、密码或系统凭据内容。

本文件在 PyPI 上传和公网回归完成后生成，因此没有被反向写入已经发布的 wheel/sdist，也没有为加入日志而重建或改变已发布产物。

## 2. 发布前状态与决策

1. 在线核实 PyPI 已存在 `crc-lnm-medical-agent 1.0.19`，因此修改后的代码不能继续使用 1.0.19 文件名发布。
2. 本地 `pyproject.toml` 初始版本为 `1.0.19`，`dist/` 中也只有旧的 1.0.19 wheel 和 sdist。
3. 工作树在本次发布前并非干净状态，已经存在文档、报告及若干未跟踪发布材料。本流程没有执行 `git reset`、`git checkout --` 或其他丢弃用户修改的操作。
4. 环境变量中没有 `TWINE_USERNAME`、`TWINE_PASSWORD` 或 `PYPI_API_TOKEN`，用户目录中没有 `.pypirc`。后续 Twine 通过本机凭据链完成认证；凭据明文没有进入命令行或日志。
5. 本次哈希精简改变了实际分发代码和工具响应，因此决定发布为新补丁版本 `1.0.20`。

## 3. 哈希精简内容

### 3.1 删除的文件

- `src/crc_lnm_mcp/assets/model/model_runtime.sha256`
- `src/crc_lnm_mcp/inference/checksums.py`

### 3.2 转换清单

从 `conversion_manifest.json` 删除：

- 66 个数组条目的 `sha256`；
- 顶层 `source_weight_sha256`；
- 顶层 `runtime_asset_sha256`。

仍保留每个数组的名称、来源键、shape、dtype 和 parameter count。运行时仍验证完整数组 inventory、形状、类型、参数量和有限值。

### 3.3 部署清单

从 `deployment_manifest.json` 删除：

- `feature_order_sha256`
- `source_model_sha256`
- `conversion_manifest_sha256`
- `model_architecture_sha256`
- `model_config_sha256`
- `preprocessing_sha256`
- `preprocessing_metadata_sha256`
- `schema_sha256`

保留 `runtime_asset_sha256`，发布门禁继续对 wheel 内的 `model_runtime.npz` 重新计算并核对整体 SHA256。

### 3.4 工具和服务输出

- 删除进程内 artifact 的 `content_sha256` 计算和公开字段；
- 删除 CT、病理特征顺序哈希及相关 `hashlib` 导入；
- 删除模型信息中的源模型、运行时和特征顺序哈希；
- 删除预测 payload 中的源模型和运行时哈希；
- 将预测 `model_version` 从运行时 SHA256 改为 `seed_2024`；
- 从六个工具和通用错误响应的 provenance 删除 `model_feature_order_sha256`。

### 3.5 有意保留的完整性边界

- `uv.lock` 依赖哈希；
- `RELEASE_CHECKSUMS.sha256` 发布产物哈希；
- 部署清单中的运行时整体 SHA256；
- 转换前源模型身份校验；
- 演示病例 payload 校验；
- 内部 `case_binding_sha256`，用于阻止跨病例或跨 trace 的产物误配。

## 4. 版本升级操作

以下当前发行引用从 `1.0.19` 更新为 `1.0.20`：

- `pyproject.toml`
- `README.md`
- `CHANGELOG.md`（新增 1.0.20 条目，保留历史 1.0.19 条目）
- `deployment_manifest.json` 的 `package_version`
- `runtime.py` 与六个工具中的 `service_version`
- `scripts/build_release_artifacts.py`
- `scripts/check_release.py`
- `scripts/release_verify_full.ps1`
- `scripts/select_single_model.py`
- `scripts/smoke_stdio.py`
- 版本一致性、跨平台门禁和源码可移植性测试
- GitHub Actions 工作流

工作流文件由：

```text
.github/workflows/release-matrix-1.0.19.yml
```

改名为：

```text
.github/workflows/release-matrix-1.0.20.yml
```

并同步更新 workflow 名称、artifact 名称、wheel 路径、安装路径和 canary 参数。

## 5. 旧产物处理

原计划删除旧构建产物，但递归删除命令被执行环境安全策略阻止。随后改用可恢复的移动操作：

- `dist/` → `dist-1.0.19-backup/`
- `crc-lnm-medical-agent-1.0.19-source.zip` → `crc-lnm-medical-agent-1.0.19-source.zip.backup`
- 创建新的空 `dist/` 用于 1.0.20 构建。

因此旧的 1.0.19 产物没有丢失，也没有参与 1.0.20 上传。

## 6. 正式本地发布验收

执行命令：

```powershell
powershell -ExecutionPolicy Bypass -File scripts/release_verify_full.ps1
```

脚本真实执行了以下步骤：

1. 完整 pytest；
2. 构建 sdist 与 wheel；
3. `python -m twine check dist\*`；
4. wheel 内容和发布契约检查；
5. wheel inspection；
6. 强制重装新 wheel；
7. `pip check`；
8. 再次运行完整 pytest；
9. 六个独立 STDIO 工具冒烟；
10. 六工具完整串联冒烟；
11. 安装后运行时不变量检查；
12. 生成 source ZIP；
13. 生成三个发布产物的 SHA256；
14. 对 wheel 与 source ZIP 再次执行发布检查。

验收结果：

```text
83 passed, 5 skipped, 1 warning
RELEASE CHECKS: PASS
WINDOWS FULL RELEASE VERIFICATION: PASS
```

唯一 warning 是 `importlib.abc.Traversable` 针对 Python 3.14 的弃用提示，不影响当前 Python 3.10–3.12 支持或本次发布。

六工具完整串联结果：

- `crc_lnm_get_model_info`：PASS
- `crc_lnm_case_data_qc`：PASS
- `crc_lnm_prepare_ct_features`：PASS
- `crc_lnm_prepare_pathology_features`：PASS
- `crc_lnm_predict_multimodal`：PASS
- `crc_lnm_generate_report`：PASS
- 工具总数：6
- 模型版本：1.0.20 / `seed_2024`
- 预测概率：`0.5726382732391357`
- 模型加载次数：1
- 重复预测结果一致：是
- Torch 导入：否
- 外部网络违规：无
- 子进程泄漏：无
- 任意工作目录文件写入：无

## 7. 本地产物

### 7.1 PyPI wheel

```text
文件：dist/crc_lnm_medical_agent-1.0.20-py3-none-any.whl
大小：2,930,273 bytes
SHA256：d5cbf0ce541e89b2ee71e2923d3a22cde9f5713df8b994c2237e48f9e5fff452
```

### 7.2 PyPI source distribution

```text
文件：dist/crc_lnm_medical_agent-1.0.20.tar.gz
大小：2,923,673 bytes
SHA256：bcd479e5af71b7e06346fc8809322fd863821137b8f0aa3cc5902ed1306531b4
```

### 7.3 完整源码归档

```text
文件：crc-lnm-medical-agent-1.0.20-source.zip
归档文件数：314
SHA256：240840e6e22019f07aa5c9b6fe1c5f358c412f09ec9245c6bf3196a86806c89f
```

以上三条已写入 `RELEASE_CHECKSUMS.sha256`。

## 8. PyPI 上传

### 8.1 第一次尝试

执行了非交互上传，用户名使用标准 token 用户名 `__token__`，未把密码或 token 放入命令：

```powershell
python -m twine upload --non-interactive --username __token__ <wheel> <sdist>
```

该次尝试在上传进度为 0% 时失败，原因是 Windows GBK 控制台无法编码 Rich 进度符号：

```text
UnicodeEncodeError: 'gbk' codec can't encode character '\u2022'
```

失败发生在 Twine 进度渲染阶段，没有形成 PyPI 1.0.20 部分发布。

### 8.2 第二次尝试

设置 UTF-8、关闭彩色/进度条后重新执行：

```powershell
$env:PYTHONUTF8='1'
$env:PYTHONIOENCODING='utf-8'
$env:NO_COLOR='1'
python -m twine upload --non-interactive --disable-progress-bar --username __token__ <wheel> <sdist>
```

结果：

```text
Uploading crc_lnm_medical_agent-1.0.20-py3-none-any.whl
Uploading crc_lnm_medical_agent-1.0.20.tar.gz
View at: https://pypi.org/project/crc-lnm-medical-agent/1.0.20/
```

上传成功。未使用 TestPyPI；原因是本机没有单独的 TestPyPI 配置，而正式产物已经通过完整本地隔离安装、协议和发布门禁。

## 9. 线上核对

PyPI 在线页面确认：

- 最新版本：`1.0.20`
- 发布时间：2026-08-08
- Python 要求：`>=3.10`
- wheel 与 sdist 均存在；
- README 正确展示 1.0.20 哈希精简说明；
- 启动方式仍为 `uvx crc-lnm-medical-agent`。

线上文件 SHA256：

```text
wheel：d5cbf0ce541e89b2ee71e2923d3a22cde9f5713df8b994c2237e48f9e5fff452
sdist：bcd479e5af71b7e06346fc8809322fd863821137b8f0aa3cc5902ed1306531b4
```

线上 SHA256 与本地构建产物完全一致。

## 10. PyPI 公网干净安装验证

在系统临时目录创建全新 Python 3.12 虚拟环境，没有使用本地 wheel，执行：

```powershell
python -m pip install --no-cache-dir crc-lnm-medical-agent==1.0.20 psutil
```

结果：

```text
Successfully installed crc-lnm-medical-agent-1.0.20
INSTALLED_VERSION=1.0.20
```

随后使用该虚拟环境中从 PyPI 安装的 console script 执行六工具完整串联：

```text
status=PASS
target_tool=full_pipeline
package_version=1.0.20
called_tools=6/6
network_violations=[]
leaked_child_processes=[]
cwd_files_created=[]
```

完整 JSON 保存在：

```text
reports/pypi_1.0.20_post_publish_smoke.json
```

## 11. 未执行的仓库操作

本流程没有执行：

- `git add`
- Git commit
- Git push
- Git tag
- GitHub Release
- ModelScope 重新部署

PyPI 1.0.20 已真实发布，但 GitHub 当前工作树仍有未提交修改。发布后仍应进行代码审查、提交和推送，并让 ModelScope 重新解析无版本号命令 `uvx crc-lnm-medical-agent`。

## 12. 最终结论

`crc-lnm-medical-agent 1.0.20` 已完成版本升级、构建、完整本地验收、PyPI 上传、线上哈希核对以及从 PyPI 公网重新安装后的六工具串联验证。PyPI 发布成功，线上产物与本地正式构建产物一致。
