# Googledrive Workflow

## 工作流概述

Automated workflow: Googledrive Workflow. This workflow integrates 14 different services: convertToFile, stickyNote, formTrigger, code, splitOut. It contains 49 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0625_Splitout_Code_Create_Triggered.json`
- **工作流名称**: Googledrive Workflow
- **触发方式**: 自动触发
- **节点数量**: 27 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Sheets**
- **No Op**

## 工作流结构

- **功能节点**: 27 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 10 个连接

### 节点列表

#### 主要功能节点

1. **create_folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: folder
2. **input_brief** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **new_lines** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **input_sections** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **section_text** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
7. **Sort** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
8. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
9. **final_article** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **set_introduction** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
12. **receive_topic** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
13. **add_row** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
14. **topic_variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **markdown_to_file** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
16. **split_out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
17. **section_starts_with_#** (`if`)
   - This if node performs automated tasks as part of the workflow.
18. **25_percent_chance** (`if`)
   - This if node performs automated tasks as part of the workflow.
19. **set_section_content** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **add_2_new_lines** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **final_article_file** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
22. **upload_fiinalArticle** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
23. **update_article_link** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
24. **upload_outline_file** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
25. **section_paragraphs** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
26. **change_section_format** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
27. **create_outline** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:52.860174
- **更新时间**: 2025-09-29T07:07:52.860188
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
