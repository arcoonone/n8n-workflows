# Stickynote Workflow

## 工作流概述

Automated workflow: Stickynote Workflow. This workflow integrates 15 different services: webhook, stickyNote, httpRequest, microsoftOutlook, code. It contains 52 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1274_Webhook_Code_Automate_Webhook.json`
- **工作流名称**: Stickynote Workflow
- **触发方式**: Webhook触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Erp Next**
- **Http Request**
- **Microsoft Outlook**
- **No Op**
- **Whats App**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 48 个连接

### 节点列表

#### 主要功能节点

1. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
2. **ApplicantData** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **ERPNext - Reject if Resume not Attached** (`erpNext`)
   - This erpNext node performs automated tasks as part of the workflow.
   - 操作: update
4. **Applied Against Job** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **ERPNext - Hold Applicant** (`erpNext`)
   - This erpNext node performs automated tasks as part of the workflow.
   - 操作: update
6. **Get Job Opening** (`erpNext`)
   - This erpNext node performs automated tasks as part of the workflow.
   - 操作: get
7. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
8. **Convert to Fields** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **If score less than 80** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Reject Applicant** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Update Applicant Data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Reume Attachment Link** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Resume Link Provided** (`if`)
   - This if node performs automated tasks as part of the workflow.
14. **Accept Applicant** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
16. **File Type** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
17. **Download PDF Resume** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **PDF to Text** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
19. **Txt File to Text (Example)** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: text
20. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
21. **Recruitment AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
22. **Microsoft Outlook** (`microsoftOutlook`)
   - This microsoftOutlook node performs automated tasks as part of the workflow.
23. **WhatsApp Business Cloud** (`whatsApp`)
   - This whatsApp node performs automated tasks as part of the workflow.
   - 操作: send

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

- **创建时间**: 2025-09-29T07:08:01.110775
- **更新时间**: 2025-09-29T07:08:01.110794
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
