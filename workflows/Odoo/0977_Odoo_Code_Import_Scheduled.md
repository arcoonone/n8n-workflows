# Import Odoo Product Images from Google Drive

## 工作流概述

Automated workflow: Import Odoo Product Images from Google Drive. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `0977_Odoo_Code_Import_Scheduled.json`
- **工作流名称**: Import Odoo Product Images from Google Drive
- **触发方式**: 定时触发, 手动触发
- **节点数量**: 19 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Chat**
- **Google Drive**
- **Odoo**

## 工作流结构

- **功能节点**: 19 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **Filter Images** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
2. **Find Files** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
3. **Decorate Images** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
5. **Move Images** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: move
6. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
7. **Sum Images** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
8. **Announce** (`googleChat`)
   - This googleChat node performs automated tasks as part of the workflow.
9. **Find Templates** (`odoo`)
   - This odoo node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: custom
10. **Download Images Templates** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
11. **Update Images Templates** (`odoo`)
   - This odoo node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: custom
12. **Find Products** (`odoo`)
   - This odoo node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: custom
13. **Download Images Products** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
14. **Update Images Products** (`odoo`)
   - This odoo node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: custom
15. **Convert Base64 Images Templates** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
16. **Convert Base64 Images Products** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
17. **Search Old Images** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
18. **Drop Old Images** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: deleteFile
19. **Click Manual** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.

## 工作流配置

- **时区**: UTC
- **执行超时**: 3600秒
- **失败重试**: ✅ 启用
  - 重试次数: 3

## 使用说明

### 前置要求

1. 确保已安装 n8n 工作流自动化工具
2. 配置所需的集成服务凭证
3. 检查并更新工作流中的环境变量

### 配置步骤

1. **导入工作流**: 将此 JSON 文件导入到 n8n 中
2. **配置凭证**: 为所有集成节点配置相应的 API 凭证
3. **测试执行**: 在测试模式下运行工作流，验证各节点功能
4. **激活工作流**: 确认无误后激活工作流投入使用

### 注意事项

- 请确保所有 API 凭证已正确配置
- 建议先在测试环境中验证工作流
- 定期检查工作流执行日志，及时发现问题
- 根据实际需求调整节点参数和连接逻辑

## 元数据

- **创建时间**: 2025-09-29T07:07:51.180026
- **更新时间**: 2025-09-29T07:07:51.180037
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
