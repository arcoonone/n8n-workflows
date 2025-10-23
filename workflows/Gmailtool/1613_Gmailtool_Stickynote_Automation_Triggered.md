# Gmail MCP Server

## 工作流概述

Automated workflow: Gmail MCP Server. This workflow integrates 3 different services: gmailTool, stickyNote, mcpTrigger. It contains 27 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1613_Gmailtool_Stickynote_Automation_Triggered.json`
- **工作流名称**: Gmail MCP Server
- **触发方式**: 手动触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail Tool**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Manual Trigger** (`manualTrigger`)
2. **addLabels** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: addLabels
3. **delete** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: delete
4. **get** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: get
5. **search** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: getAll
6. **markAsRead** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: markAsRead
7. **markAsUnread** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: markAsUnread
8. **reply** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: reply
9. **removeLabels** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: removeLabels
10. **getLabels** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 资源: label
11. **getLabel** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: label
12. **deleteLabel** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: label
13. **createLabel** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: create
   - 资源: label
14. **deleteDraft** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: draft
15. **createDraft** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 资源: draft
16. **getDraft** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: draft
17. **getManyDrafts** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: draft
18. **getManyThreads** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 资源: thread
19. **getThread** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: thread
20. **addLabelThread** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: addLabels
   - 资源: thread
21. **removeLabelThread** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: removeLabels
   - 资源: thread
22. **replyThread** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
   - 操作: reply
   - 资源: thread
23. **Gmail MCP Server** (`noOp`)
   - This mcpTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:45.199859
- **更新时间**: 2025-09-29T07:07:45.199923
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
