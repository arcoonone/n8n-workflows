# Textclassifier Workflow

## 工作流概述

Automated workflow: Textclassifier Workflow. This workflow integrates 18 different services: textClassifier, filter, stickyNote, code, scheduleTrigger. It contains 36 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0816_Splitout_Code_Automation_Scheduled.json`
- **工作流名称**: Textclassifier Workflow
- **触发方式**: 自动触发, 定时触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Discord**
- **No Op**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 6 个连接

### 节点列表

#### 主要功能节点

1. **Spam Detection** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
2. **Get Recent Messages** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: message
3. **Only Once** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
   - 操作: removeItemsSeenInPreviousExecutions
4. **Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **Warn User** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
   - 资源: message
6. **Warn User Only** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
   - 资源: message
7. **Group By User** (`code`)
   - This code node performs automated tasks as part of the workflow.
8. **For Each User...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Message to List** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Notify Moderators with Send & Wait** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
   - 操作: sendAndWait
   - 资源: message
12. **Flag as Spam** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Flag as Not Spam** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
15. **Spam Messages Only** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
16. **Has Flagged Messages?** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Get Message IDs** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Delete Messages** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
   - 操作: deleteMessage
   - 资源: message
19. **Receive Instructions** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
20. **Moderation Subworkflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
21. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
22. **No Action Taken** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
23. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.343047
- **更新时间**: 2025-09-29T07:07:53.343059
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
