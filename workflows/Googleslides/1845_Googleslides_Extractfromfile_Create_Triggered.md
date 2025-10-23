# Create Custom Presentations per Lead

## 工作流概述

Automated workflow: Create Custom Presentations per Lead. This workflow integrates 9 different services: stickyNote, googleDriveTrigger, googleSlides, googleDrive, switch. It contains 24 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1845_Googleslides_Extractfromfile_Create_Triggered.json`
- **工作流名称**: Create Custom Presentations per Lead
- **触发方式**: 自动触发
- **节点数量**: 12 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Drive Trigger**
- **Google Sheets**
- **Google Slides**

## 工作流结构

- **功能节点**: 12 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 10 个连接

### 节点列表

#### 主要功能节点

1. **Download by ID** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
2. **MoveToLeadListFolder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: move
3. **Add Presentation ID to Lead List** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
4. **Get all Leads** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
5. **Create new Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 资源: spreadsheet
6. **Merge Data for new Lead Document** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
7. **New Leads Arrived** (`googleDriveTrigger`)
   - This googleDriveTrigger node performs automated tasks as part of the workflow.
8. **File Type?** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
9. **Combine Empty New Document with CSV Data** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
10. **Create Custom Presentation** (`googleSlides`)
   - This googleSlides node performs automated tasks as part of the workflow.
   - 操作: replaceText
11. **Extract Information from CSV file** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
12. **Copy Presentation Template** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: copy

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

- **创建时间**: 2025-09-29T07:07:45.546366
- **更新时间**: 2025-09-29T07:07:45.546381
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
