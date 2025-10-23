# Gmailtrigger Workflow

## 工作流概述

Automated workflow: Gmailtrigger Workflow. This workflow integrates 11 different services: convertToFile, stickyNote, httpRequest, code, gmailTrigger. It contains 33 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0671_Code_Converttofile_Create_Webhook.json`
- **工作流名称**: Gmailtrigger Workflow
- **触发方式**: 自动触发, 自动触发
- **节点数量**: 19 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail Trigger**
- **Http Request**
- **Jira**
- **Microsoft Outlook Trigger**
- **No Op**

## 工作流结构

- **功能节点**: 19 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 29 个连接

### 节点列表

#### 主要功能节点

1. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
2. **Microsoft Outlook Trigger** (`microsoftOutlookTrigger`)
   - This microsoftOutlookTrigger node performs automated tasks as part of the workflow.
3. **Screenshot HTML** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Retrieve Screenshot** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Set Outlook Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Set Gmail Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Retrieve Headers of Email** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Format Headers** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Analyze Email with ChatGPT** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
10. **Create Potentially Malicious Ticket** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
11. **Create Potentially Benign Ticket** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
12. **Rename Screenshot** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **Set Jira ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Upload Screenshot of Email to Jira** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 资源: issueAttachment
15. **Upload Email Body to Jira** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 资源: issueAttachment
16. **Convert Email Body to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
17. **Set Email Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Rename Email Body Screenshot** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Check if Malicious** (`if`)
   - This if node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.706868
- **更新时间**: 2025-09-29T07:07:42.706886
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
