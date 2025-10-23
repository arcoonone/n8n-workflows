# Email mailbox as Todoist tasks

## 工作流概述

Automated workflow: Email mailbox as Todoist tasks. This workflow integrates 13 different services: stickyNote, scheduleTrigger, agent, outputParserStructured, merge. It contains 27 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1749_Todoist_Schedule_Send_Scheduled.json`
- **工作流名称**: Email mailbox as Todoist tasks
- **触发方式**: 手动触发, 定时触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Read Imap**
- **Gmail**
- **No Op**
- **Todoist**

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Mark As Read** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: markAsRead
3. **Star** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: addLabels
4. **Get Starred From Inbox** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: getAll
5. **Get Unread From Inbox** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: getAll
6. **If Task Not Exist** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
8. **Structure Output Todoist Ready** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
9. **If AI responded properly** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Create Todoist Task** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
11. **Get Full Message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: get
12. **Summarize Message** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
13. **Enrich Emails With Tasks** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
14. **Enrich Tasks with Emails** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
15. **If Email Unstarred (Not Exist)** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Close Task** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: close
17. **Email Trigger (IMAP)** (`emailReadImap`)
   - This emailReadImap node performs automated tasks as part of the workflow.
18. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
19. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
20. **Merge Starred and Unread Messages** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
21. **Get Open Tasks** (`todoist`)
   - This todoist node performs automated tasks as part of the workflow.
   - 操作: getAll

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

- **创建时间**: 2025-09-29T07:07:58.116286
- **更新时间**: 2025-09-29T07:07:58.116319
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
