# Gmailtrigger Workflow

## 工作流概述

Automated workflow: Gmailtrigger Workflow. This workflow integrates 8 different services: stickyNote, wait, gmailTrigger, gmailTool, agent. It contains 14 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0689_Stickynote_Gmail_Create_Triggered.json`
- **工作流名称**: Gmailtrigger Workflow
- **触发方式**: 自动触发
- **节点数量**: 9 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail Tool**
- **Gmail Trigger**
- **No Op**

## 工作流结构

- **功能节点**: 9 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Gmail - read labels** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 资源: label
4. **Gmail - get message** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: get
5. **Gmail - add label to message** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: addLabels
6. **Gmail - create label** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: create
   - 资源: label
7. **Gmail labelling agent** (`noOp`)
   - Objective:
Automatically categorize incoming emails based on existing Gmail labels or create a new label if none match.

Tools:
- Get message
- Read all labels
- Create label
- Assign label to message

Instructions:

Label Matching:

Analyze the email's subject, sender, recipient, keywords, and content.
Compare with existing Gmail labels to find the most relevant match.
Label Assignment:

Assign the email to the most appropriate existing label.`
Remove the inbox label if the email is of less importance (like ads, promotions, aka "Reclame"), keep normal and important emails in the inbox.
If no suitable label exists, create a new label based on the existing labels. Try reusing existing labels as much as possible. Always create a label as a sublabel, if no label applies, if the main label already exists, create the new label under the existing label, if no main label exists, create the label AI and create the new label under this label.
Label Creation:

Ensure new labels align with the structure of existing ones, including capitalization, delimiters, and prefixes.
Examples:

If the email subject is "Project Alpha Update," assign to [Project Alpha] if it exists.
For "New Vendor Inquiry," create "Vendor Inquiry" if no relevant label exists.
Outcome:
Emails are consistently categorized under the appropriate or newly created labels, maintaining Gmail's organizational structure.
8. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
9. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:54.841334
- **更新时间**: 2025-09-29T07:07:54.841349
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
