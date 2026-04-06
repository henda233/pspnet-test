import sys

def check():
    print(f"Python: {sys.version}")
    
    # 1. 检查 torch
    import torch
    print(f"PyTorch: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA version: {torch.version.cuda}")
        print(f"GPU: {torch.cuda.get_device_name(0)}")
    
    # 2. 检查 torchvision
    import torchvision
    print(f"Torchvision: {torchvision.__version__}")
    
    # 3. 检查 smp
    import segmentation_models_pytorch as smp
    print(f"SMP: {smp.__version__}")
    
    # 4. 检查其他依赖
    import cv2, matplotlib, numpy, tqdm
    print(f"OpenCV: {cv2.__version__}")
    print(f"Matplotlib: {matplotlib.__version__}")
    print(f"NumPy: {numpy.__version__}")
    
    # 5. 测试创建 PSPNet 模型
    print("\n创建 PSPNet 模型测试...")
    model = smp.PSPNet(
        encoder_name="resnet34",
        encoder_weights="imagenet",
        in_channels=3,
        classes=1,
    )
    print(f"模型创建成功: {type(model).__name__}")
    
    # 6. 测试 CUDA 推理
    if torch.cuda.is_available():
        print("\n测试 GPU 推理...")
        model = model.cuda()
        x = torch.randn(1, 3, 256, 256).cuda()
        with torch.no_grad():
            y = model(x)
        print(f"输出形状: {y.shape}")
        print("✅ GPU 推理测试通过")
    
    print("\n✅ 所有依赖安装正确!")

if __name__ == "__main__":
    check()