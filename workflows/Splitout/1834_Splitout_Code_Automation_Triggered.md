# AI Logo Sheet Extractor to Airtable

## 工作流概述

Automated workflow: AI Logo Sheet Extractor to Airtable. This workflow integrates 15 different services: stickyNote, formTrigger, airtable, code, agent. It contains 45 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1834_Splitout_Code_Automation_Triggered.json`
- **工作流名称**: AI Logo Sheet Extractor to Airtable
- **触发方式**: 自动触发
- **节点数量**: 33 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **No Op**

## 工作流结构

- **功能节点**: 33 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
2. **Retrieve and Parser Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
3. **JSON it** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
5. **Check if Attribute exists** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
6. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
7. **Map Attribute ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Loop Over Attributes** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **All Attributes** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Wait for Attribute Creation** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
11. **Change each Attribute to the corresponding RecID** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **Split Out Tools** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **Split Out each Attribute String** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
14. **Generate Unique Hash for Name** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
15. **Create if not Exist** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
16. **Merge Old Data + RecID** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
17. **Only what we need** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Determine Attributes we should save** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Split Out similar** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
20. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
21. **Generate Unique Hash for Similar** (`crypto`)
   - This crypto node performs automated tasks as part of the workflow.
22. **It Should exists** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
23. **All Similar** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Merge2** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
25. **Change each Smiliar to the corresponding RecID** (`code`)
   - This code node performs automated tasks as part of the workflow.
26. **Determine Similar we should save** (`code`)
   - This code node performs automated tasks as part of the workflow.
27. **Save all this juicy data** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
28. **Map Agent Input** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **gpt-4o** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
30. **Table: Tools** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
31. **Table: Attributes** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
32. **make it a readable list** (`html`)
   - This html node performs automated tasks as part of the workflow.
33. **Get Schema** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: getSchema
   - 资源: base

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

- **创建时间**: 2025-09-29T07:07:54.512382
- **更新时间**: 2025-09-29T07:07:54.512390
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
