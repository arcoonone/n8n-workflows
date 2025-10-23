# Plex Automatic Throttler

## 工作流概述

Production-ready workflow: Plex Automatic Throttler. This workflow has been optimized for production use with comprehensive error handling, security, and documentation.

## 基本信息

- **文件名**: `0083_Noop_HTTP_Automation_Webhook.json`
- **工作流名称**: Plex Automatic Throttler
- **触发方式**: Webhook触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Webhook** (`webhook`)
2. **Switch** (`switch`)
3. **Resume** (`noOp`)
4. **Check if Local** (`if`)
5. **Play** (`noOp`)
6. **Don't Do Anything** (`noOp`)
7. **Pause** (`noOp`)
8. **Stop** (`noOp`)
9. **Get QB Cookie** (`httpRequest`)
10. **Get QB Cookie1** (`httpRequest`)
11. **Global Variables** (`set`)
12. **Check Throttle State** (`httpRequest`)
13. **Check if Throttled** (`if`)
14. **Do Nothing** (`noOp`)
15. **Check Throttle State2** (`httpRequest`)
16. **Check if Throttled1** (`if`)
17. **Do Nothing1** (`noOp`)
18. **Throttle Connection** (`noOp`)
19. **Resume Downloads** (`noOp`)
20. **Disable Throttle** (`httpRequest`)
21. **Enable Throttle** (`httpRequest`)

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

- **创建时间**: 2025-09-29T07:07:51.071331
- **更新时间**: 2025-09-29T07:07:51.071349
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
