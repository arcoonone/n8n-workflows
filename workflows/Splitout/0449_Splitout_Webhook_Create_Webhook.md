# Httprequest Workflow

## 工作流概述

Automated workflow: Httprequest Workflow. This workflow integrates 11 different services: webhook, filter, httpRequest, stickyNote, splitOut. It contains 26 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0449_Splitout_Webhook_Create_Webhook.json`
- **工作流名称**: Httprequest Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 14 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 14 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 20 个连接

### 节点列表

#### 主要功能节点

1. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
3. **has intensity data?** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **No intensity data available for video** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
5. **intensity > 0.6** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
6. **Filter out moments close to each other** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
7. **Input variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
9. **Create each moment (human readable)** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
11. **millisecs to seconds** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **prepare response** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Respond with "no results"** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
14. **Respond with moments** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:52.568065
- **更新时间**: 2025-09-29T07:07:52.568094
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
