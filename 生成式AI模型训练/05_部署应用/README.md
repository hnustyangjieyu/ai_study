# 部署应用目录

本目录用于存放模型部署和应用相关的代码。

## 📂 建议的子目录结构

```
05_部署应用/
├── api/                   # API服务代码
├── docker/                # Docker配置
├── deployment/            # 部署配置（K8s等）
└── README.md              # 本文件
```

## 📋 部署检查清单

- [ ] 模型导出完成
- [ ] API服务开发完成
- [ ] Docker镜像构建完成
- [ ] 部署环境配置完成
- [ ] 监控系统配置完成

## 🚀 部署示例

```bash
# 构建Docker镜像
docker build -t my-model:latest .

# 运行服务
docker run -p 8000:8000 my-model:latest
```

