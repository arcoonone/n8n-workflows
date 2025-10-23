# Splitout Workflow

## 工作流概述

Automated workflow: Splitout Workflow. This workflow integrates 15 different services: filter, stickyNote, code, toolSerpApi, scheduleTrigger. It contains 44 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0528_Splitout_GoogleCalendar_Create_Scheduled.json`
- **工作流名称**: Splitout Workflow
- **触发方式**: 定时触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 14 个连接

### 节点列表

#### 主要功能节点

1. **For Each User ID...** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
2. **Get User** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 资源: user
3. **Search for Invite Requests** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 操作: search
4. **Get Existing Invite EventID** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Should Create Event?** (`if`)
   - This if node performs automated tasks as part of the workflow.
6. **Create Event** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
7. **Get Invite Reactions** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: reaction
8. **Get Invite Replies** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 操作: replies
   - 资源: channel
9. **Extract Invite Reactions** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Get Old EventId** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Add Attendee to Event** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 操作: update
12. **Get Event Details** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 操作: get
13. **Is Attending** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
14. **Get User Email** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Should Add Attendee?** (`if`)
   - This if node performs automated tasks as part of the workflow.
16. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
17. **SerpAPI** (`noOp`)
   - This toolSerpApi node performs automated tasks as part of the workflow.
18. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
19. **Wikipedia** (`noOp`)
   - This toolWikipedia node performs automated tasks as part of the workflow.
20. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
21. **Reply Invite with EventId** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
22. **Calendar Event Booking Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:52.657160
- **更新时间**: 2025-09-29T07:07:52.657174
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
