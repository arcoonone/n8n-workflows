# Extractfromfile Workflow

## 工作流概述

Automated workflow: Extractfromfile Workflow. This workflow integrates 13 different services: webhook, stickyNote, outputParserItemList, splitInBatches, chainLlm. It contains 32 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1335_Googledocs_Webhook_Process_Webhook.json`
- **工作流名称**: Extractfromfile Workflow
- **触发方式**: Webhook触发
- **节点数量**: 13 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Docs**
- **No Op**
- **Slack**

## 工作流结构

- **功能节点**: 13 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 16 个连接

### 节点列表

#### 主要功能节点

1. **Get RFP Data** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
2. **Item List Output Parser** (`noOp`)
   - This outputParserItemList node performs automated tasks as part of the workflow.
3. **For Each Question...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
4. **Set Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **Create new RFP Response Document** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
6. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
7. **Send Chat Notification** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
8. **Send Email Notification** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
9. **Add Metadata to Response Doc** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
   - 操作: update
10. **Record Question & Answer in Response Doc** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
   - 操作: update
11. **Answer Question with Context** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 资源: assistant
12. **Wait for Request** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
13. **Extract Questions From RFP** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:45.350662
- **更新时间**: 2025-09-29T07:07:45.350690
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
