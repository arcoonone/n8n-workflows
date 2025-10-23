# Line Save File to Google Drive and Log File's URL

## 工作流概述

Automated workflow: Line Save File to Google Drive and Log File's URL. This workflow integrates 9 different services: webhook, stickyNote, httpRequest, code, merge. It contains 40 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1924_Code_Webhook_Export_Webhook.json`
- **工作流名称**: Line Save File to Google Drive and Log File's URL
- **触发方式**: Webhook触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Sheets**
- **Http Request**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 34 个连接

### 节点列表

#### 主要功能节点

1. **Get Config** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
2. **Create Date Folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: folder
3. **Set Date Folder ID** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Create File Type Folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: folder
5. **Upload File to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
6. **Determine Folder Info** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Search Date Folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
8. **Merge Event and Config Data** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
9. **Check Existing Date Folder** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Check Existing File Type Folder** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **Merge Final Parent Folder Data** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
12. **Search File Type Folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
13. **Set File Type Folder ID** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Configure Final Parent Folder ID** (`code`)
   - This code node performs automated tasks as part of the workflow.
15. **Process Event and Config Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **Get File Binary Content** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Log File Details to Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
18. **Check Reply Enabled Flag** (`if`)
   - This if node performs automated tasks as part of the workflow.
19. **Check if Store by Date is Enabled** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Check if Store by File Type is Enabled** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **LINE Webhook Listener** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
22. **Send LINE Reply Message** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Validate File Type** (`code`)
   - This code node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.857226
- **更新时间**: 2025-09-29T07:07:43.857255
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
