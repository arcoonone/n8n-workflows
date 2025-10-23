# Scheduletrigger Workflow

## 工作流概述

Automated workflow: Scheduletrigger Workflow. This workflow integrates 17 different services: microsoftOutlook, httpRequest, stickyNote, microsoftExcel, scheduleTrigger. It contains 36 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0833_Splitout_Schedule_Create_Webhook.json`
- **工作流名称**: Scheduletrigger Workflow
- **触发方式**: 定时触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Microsoft Excel**
- **Microsoft Outlook**
- **No Op**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 10 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **Get Subscribers** (`microsoftExcel`)
   - This microsoftExcel node performs automated tasks as part of the workflow.
   - 操作: readRows
   - 资源: worksheet
3. **Get Unique Categories** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
6. **Collect Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Categories to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **For Each Category** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **Workflows to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Workflow Summarizer** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
11. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
12. **Fetch Latest 10 per Category** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
14. **Get Relevant Workflows** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Flatten Workflows** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Remove Already Seen** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
   - 操作: removeItemsSeenInPreviousExecutions
17. **Workflow to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
18. **Combine Workflows** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
19. **Has New Workflows?** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **With User Reference** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Generate HTML Template** (`html`)
   - This html node performs automated tasks as part of the workflow.
22. **Parse Rows** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Send Daily Digest** (`microsoftOutlook`)
   - This microsoftOutlook node performs automated tasks as part of the workflow.
24. **Append Category** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **For Each Subscriber** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.326769
- **更新时间**: 2025-09-29T07:07:53.326780
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
