# Httprequest Workflow

## 工作流概述

Automated workflow: Httprequest Workflow. This workflow integrates 17 different services: stickyNote, httpRequest, filter, wait, executionData. It contains 45 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0826_Wait_Splitout_Automation_Webhook.json`
- **工作流名称**: Httprequest Workflow
- **触发方式**: 自动触发, 手动触发
- **节点数量**: 27 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**

## 工作流结构

- **功能节点**: 27 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 27 个连接

### 节点列表

#### 主要功能节点

1. **Submit batch** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **Check batch status** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
4. **Get results** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Parse response** (`code`)
   - JSONL separated by newlines
6. **If ended processing** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **Batch Status Poll Interval** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
8. **Run example** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
9. **One query example** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Delete original properties** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Construct 'requests' array** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
12. **Set desired 'anthropic-version'** (`set`)
13. **Execute Workflow 'Process Multiple Prompts in Parallel with Anthropic Claude Batch API'** (`executeWorkflow`)
14. **Build batch 'request' object for single query** (`code`)
   - This code node performs automated tasks as part of the workflow.
15. **Simple Memory Store** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
16. **Fill Chat Memory with example data** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
17. **Build batch 'request' object from Chat Memory and execution data** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Load Chat Memory Data** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
19. **First Prompt Result** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
20. **Second Prompt Result** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
21. **Split Out Parsed Results** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
22. **Filter Second Prompt Results** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
23. **Filter First Prompt Results** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
24. **Join two example requests into array** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
25. **Append execution data for single query example** (`set`)
   - custom_id, model and max tokens
26. **Append execution data for chat memory example** (`set`)
   - custom_id, model and max tokens
27. **Truncate Chat Memory** (`noOp`)
   - ensure clean state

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

- **创建时间**: 2025-09-29T07:07:58.915533
- **更新时间**: 2025-09-29T07:07:58.915549
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
