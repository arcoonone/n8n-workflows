# Scheduletrigger Workflow

## 工作流概述

Automated workflow: Scheduletrigger Workflow. This workflow integrates 19 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, scheduleTrigger, lmChatOpenAi, if. It contains 40 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0819_Splitout_Schedule_Create_Scheduled.json`
- **工作流名称**: Scheduletrigger Workflow
- **触发方式**: 定时触发, 定时触发
- **节点数量**: 28 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Jira**
- **No Op**

## 工作流结构

- **功能节点**: 28 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 4 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
3. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
4. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
5. **Issues Similarity Database** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
6. **Supabase Vector Store** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
7. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
8. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
9. **Find Similar Issues + Assignees** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
10. **Check User Workflow** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 操作: getAll
11. **For Each User** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
12. **Assign User to Ticket** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 操作: update
13. **Schedule Trigger1** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
14. **Remove Duplicates** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
   - 操作: removeItemsSeenInPreviousExecutions
15. **Collect Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Get Unassigned Tickets more than 5 days** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 操作: getAll
17. **For Each Issue** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
18. **Issue Ref** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
19. **Add Comment to Issue** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 资源: issueComment
20. **Last 50 Resolved** (`jira`)
   - This jira node performs automated tasks as part of the workflow.
   - 操作: getAll
21. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
22. **Issues to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
23. **To Structured Output** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
24. **Count Assigned Open Issues per User** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
25. **Tally In-Progress Issues per User** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **Sort By Most Capacity** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
27. **If has Items?** (`if`)
   - This if node performs automated tasks as part of the workflow.
28. **Skip** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.325481
- **更新时间**: 2025-09-29T07:07:53.325496
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
