# 导入毕设所有核心依赖库（按模块分类，清晰易懂）
import torch
import torchvision
import cv2
import numpy as np
import pandas as pd
import matplotlib
import hdfs3

def verify_environment():
    """
    验证毕设所需的所有核心库是否正常可用，输出详细验证结果
    """
    print("="*60)
    print("🎉 开始验证毕设开发环境...")
    print("="*60)
    
    # 1. 验证PyTorch & Torchvision（深度学习核心）
    try:
        torch_version = torch.__version__
        torchvision_version = torchvision.__version__
        gpu_available = torch.cuda.is_available()
        print(f"✅ PyTorch 验证成功 | 版本：{torch_version}")
        print(f"✅ Torchvision 验证成功 | 版本：{torchvision_version}")
        print(f"ℹ️  GPU 可用状态：{gpu_available}（CPU版输出False为正常现象）")
    except Exception as e:
        print(f"❌ PyTorch/Torchvision 验证失败 | 错误信息：{e}")
    
    # 2. 验证OpenCV（图像处理核心）
    try:
        cv2_version = cv2.__version__
        # 额外做一个简单图像操作，验证功能正常（无外部依赖，生成测试图）
        test_img = np.zeros((224, 224, 3), dtype=np.uint8)  # 生成224×224全黑图（适配毕设分辨率）
        test_img_resized = cv2.resize(test_img, (224, 224))  # 缩放（毕设预处理核心操作）
        print(f"✅ OpenCV 验证成功 | 版本：{cv2_version} | 图像操作功能正常")
    except Exception as e:
        print(f"❌ OpenCV 验证失败 | 错误信息：{e}")
    
    # 3. 验证Pandas（数据统计与表格生成）
    try:
        pandas_version = pd.__version__
        # 创建简单鲁棒性指标表格（贴合毕设需求，验证基本功能）
        metrics_data = {
            "数据集名称": ["CIFAR-100 测试集", "Caltech-256 测试集"],
            "鲁棒性得分(RS)": [0.92, 0.89],
            "金标准一致性(GSC)": [88.5, 85.2]
        }
        metrics_df = pd.DataFrame(metrics_data)
        print(f"✅ Pandas 验证成功 | 版本：{pandas_version} | 数据表格生成正常")
    except Exception as e:
        print(f"❌ Pandas 验证失败 | 错误信息：{e}")
    
    # 4. 验证Matplotlib（结果可视化）
    try:
        matplotlib_version = matplotlib.__version__
        print(f"✅ Matplotlib 验证成功 | 版本：{matplotlib_version}")
    except Exception as e:
        print(f"❌ Matplotlib 验证失败 | 错误信息：{e}")
    
    # 5. 验证hdfs3（分布式存储读写）
    try:
        # 仅验证导入成功（Hadoop尚未搭建，暂不做连接测试）
        print(f"✅ hdfs3 验证成功 | 导入正常（后续搭建Hadoop后做连接测试）")
    except Exception as e:
        print(f"❌ hdfs3 验证失败 | 错误信息：{e}")
    
    print("="*60)
    print("🎉 环境验证完成！若所有项均为✅，即可开始毕设核心开发")
    print("="*60)

if __name__ == "__main__":
    # 调用验证函数，执行环境验证
    verify_environment()