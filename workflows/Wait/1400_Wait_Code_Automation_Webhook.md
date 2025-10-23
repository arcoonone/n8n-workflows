# AutoQoutesV2_template

## 工作流概述

Automated workflow: AutoQoutesV2_template. This workflow integrates 10 different services: stickyNote, httpRequest, wait, code, readWriteFile. It contains 53 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1400_Wait_Code_Automation_Webhook.json`
- **工作流名称**: AutoQoutesV2_template
- **触发方式**: 手动触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Sheets**
- **Http Request**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 81 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Generate Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Get image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Update image background URL** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
5. **Image-to-Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Wait image 2 min** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
7. **Wait video 5 min** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
8. **Get Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Generate Audio** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Get data from Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
11. **Update Sound background URL** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
12. **Update video background URL** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
13. **Upload Sound to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
14. **Save Video Background Locally1** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
15. **Get Binary Video Background** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Save Music Background Locally1** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
17. **Prepare Overlay Text (Quote & Author)1** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Generate Final Video Clip1** (`executeCommand`)
   - This executeCommand node performs automated tasks as part of the workflow.
19. **Initiate YouTube Resumable Upload** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Read output file** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
21. **Upload Video to YouTube** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
22. **Update Quote Upload Status** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate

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

- **创建时间**: 2025-09-29T07:07:59.271888
- **更新时间**: 2025-09-29T07:07:59.271915
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
