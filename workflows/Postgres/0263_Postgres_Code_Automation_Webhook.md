# Auto WordPress Blog Generator (GPT + Postgres + WP Media)

## 工作流概述

Automated workflow: Auto WordPress Blog Generator (GPT + Postgres + WP Media). This workflow integrates 11 different services: stickyNote, httpRequest, code, scheduleTrigger, agent. It contains 56 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0263_Postgres_Code_Automation_Webhook.json`
- **工作流名称**: Auto WordPress Blog Generator (GPT + Postgres + WP Media)
- **触发方式**: 定时触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**
- **Postgres**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 38 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Download Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Prepare Post JSON** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
6. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
7. **Load Categories** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Category Filter** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Selecting recent** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: executeQuery
10. **Picks Less Used** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **10 latest headlines** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: executeQuery
12. **New article title** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **AI Agent SEO Headings** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
14. **AI Agent SEO writer** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
15. **Merge heading** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
16. **Combines full post meta** (`code`)
   - This code node performs automated tasks as part of the workflow.
17. **Updating posts DB** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: upsert
18. **Extracting output** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Placeholder creator** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Media Upload to WP** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Post to WP** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
22. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
23. **Config** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:51.342092
- **更新时间**: 2025-09-29T07:07:51.342106
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
