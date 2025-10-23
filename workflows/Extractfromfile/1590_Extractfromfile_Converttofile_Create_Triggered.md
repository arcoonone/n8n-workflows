# Generate SQL queries from schema only - AI-powered

## 工作流概述

Automated workflow: Generate SQL queries from schema only - AI-powered. This workflow integrates 15 different services: convertToFile, stickyNote, mySql, agent, readWriteFile. It contains 34 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1590_Extractfromfile_Converttofile_Create_Triggered.json`
- **工作流名称**: Generate SQL queries from schema only - AI-powered
- **触发方式**: 手动触发
- **节点数量**: 20 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **My Sql**
- **No Op**

## 工作流结构

- **功能节点**: 20 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 5 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
3. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
4. **List all tables in a database** (`mySql`)
   - This mySql node performs automated tasks as part of the workflow.
   - 操作: executeQuery
5. **Extract database schema** (`mySql`)
   - This mySql node performs automated tasks as part of the workflow.
   - 操作: executeQuery
6. **Add table name to output** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Convert data to binary** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toJson
8. **Save file locally** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
9. **Extract data from file** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: fromJson
10. **Chat Trigger** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
11. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
12. **When clicking "Test workflow"** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
13. **Combine schema data and chat input** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Load the schema from the local file** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
15. **Extract SQL query** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Check if query exists** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Format query results** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Run SQL query** (`mySql`)
   - This mySql node performs automated tasks as part of the workflow.
   - 操作: executeQuery
19. **Prepare final output** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Combine query result and chat answer** (`merge`)
   - This merge node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:44.709662
- **更新时间**: 2025-09-29T07:07:44.709675
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
