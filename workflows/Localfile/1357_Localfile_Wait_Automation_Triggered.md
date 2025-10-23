# Localfiletrigger Workflow

## 工作流概述

Automated workflow: Localfiletrigger Workflow. This workflow integrates 23 different services: convertToFile, stickyNote, embeddingsMistralCloud, textSplitterRecursiveCharacterTextSplitter, lmChatMistralCloud. It contains 49 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1357_Localfile_Wait_Automation_Triggered.json`
- **工作流名称**: Localfiletrigger Workflow
- **触发方式**: 自动触发
- **节点数量**: 35 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**

## 工作流结构

- **功能节点**: 35 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 7 个连接

### 节点列表

#### 主要功能节点

1. **Local File Trigger** (`localFileTrigger`)
   - This localFileTrigger node performs automated tasks as part of the workflow.
2. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
3. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
4. **Embeddings Mistral Cloud** (`noOp`)
   - This embeddingsMistralCloud node performs automated tasks as part of the workflow.
5. **Mistral Cloud Chat Model** (`noOp`)
   - This lmChatMistralCloud node performs automated tasks as part of the workflow.
6. **Mistral Cloud Chat Model1** (`noOp`)
   - This lmChatMistralCloud node performs automated tasks as part of the workflow.
7. **Prep Incoming Doc** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Settings** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
10. **Get Doc Types** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Split Out Doc Types** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
12. **For Each Doc Type...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
13. **Item List Output Parser** (`noOp`)
   - This outputParserItemList node performs automated tasks as part of the workflow.
14. **Vector Store Retriever** (`noOp`)
   - This retrieverVectorStore node performs automated tasks as part of the workflow.
15. **Embeddings Mistral Cloud1** (`noOp`)
   - This embeddingsMistralCloud node performs automated tasks as part of the workflow.
16. **Qdrant Vector Store1** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
17. **Mistral Cloud Chat Model2** (`noOp`)
   - This lmChatMistralCloud node performs automated tasks as part of the workflow.
18. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
19. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
20. **Mistral Cloud Chat Model3** (`noOp`)
   - This lmChatMistralCloud node performs automated tasks as part of the workflow.
21. **Discover** (`noOp`)
   - This chainRetrievalQa node performs automated tasks as part of the workflow.
22. **2secs** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
23. **Get Generated Documents** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Generate** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
25. **Prep For AI** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **To Binary** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
27. **Export to Folder** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
28. **Get FileType** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
29. **Import File** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
30. **Extract from PDF** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
31. **Extract from DOCX** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: ods
32. **Extract from TEXT** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: text
33. **Summarization Chain** (`noOp`)
   - This chainSummarization node performs automated tasks as part of the workflow.
34. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
35. **Interview** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:48.326370
- **更新时间**: 2025-09-29T07:07:48.326383
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
