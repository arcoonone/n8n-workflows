# 🔥📈🤖 AI Agent  for n8n Creators Leaderboard - Find Popular Workflows

## 工作流概述

Automated workflow: 🔥📈🤖 AI Agent  for n8n Creators Leaderboard - Find Popular Workflows. This workflow integrates 19 different services: convertToFile, stickyNote, merge, lmChatOpenAi, chatTrigger. It contains 50 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1810_Limit_Splitout_Automate_Webhook.json`
- **工作流名称**: 🔥📈🤖 AI Agent  for n8n Creators Leaderboard - Find Popular Workflows
- **触发方式**: 自动触发
- **节点数量**: 27 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**

## 工作流结构

- **功能节点**: 27 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 21 个连接

### 节点列表

#### 主要功能节点

1. **stats_aggregate_creators** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **stats_aggregate_workflows** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Global Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Parse Workflow Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **Parse Creators Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Take Top 25 Creators** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
7. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
8. **Filter By Creator Username** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
9. **gpt-4o-mini** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
10. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
11. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
12. **Workflow Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
13. **creator-summary** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
14. **Workflow Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **n8n Creator Stats Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
16. **Save creator-summary.md** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
17. **Summary Report** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Ollama Chat Model** (`noOp`)
   - This lmChatOllama node performs automated tasks as part of the workflow.
19. **Creators Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Workflows Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Merge Creators & Workflows** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
22. **Split Out Creators** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
23. **Split Out Workflows** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
24. **Sort By Top Weekly Creator Inserts** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
25. **Sort By Top Weekly Workflow Inserts** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
26. **Take Top 300 Workflows** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
27. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:47.909668
- **更新时间**: 2025-09-29T07:07:47.909683
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
