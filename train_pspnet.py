"""
基于需求2的Unet训练代码修改
适配RTX 3050 4GB显存，使用PSPNet模型，训练50轮
配置: batch_size=4, input=256x256, epochs=50
"""

import logging
import os

import cv2
import matplotlib.pyplot as plt
import numpy as np
import torch
from torch.optim import lr_scheduler
from torch.utils.data import DataLoader
from torch.utils.data import Dataset as BaseDataset
from tqdm import tqdm

import segmentation_models_pytorch as smp

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%d:%m:%Y %H:%M:%S",
)

# ----------------------------
# Set the device to GPU if available
# ----------------------------
device = "cuda" if torch.cuda.is_available() else "cpu"
logging.info(f"Using device: {device}")
if device == "cpu":
    os.system("export OMP_NUM_THREADS=64")
    torch.set_num_threads(os.cpu_count())

# ----------------------------
# Download the CamVid dataset, if needed
# ----------------------------
main_dir = "./binary_segmentation_data/"

data_dir = os.path.join(main_dir, "dataset")
if not os.path.exists(data_dir):
    logging.info("Loading data...")
    os.system(f"git clone https://github.com/alexgkendall/SegNet-Tutorial {data_dir}")
    logging.info("Done!")

# Create a directory to store the output masks
output_dir = os.path.join(main_dir, "pspnet_output")
os.makedirs(output_dir, exist_ok=True)

# Create a directory to store model checkpoints
checkpoint_dir = os.path.join(main_dir, "pspnet_checkpoints")
os.makedirs(checkpoint_dir, exist_ok=True)

# ----------------------------
# Define the hyperparameters
# ----------------------------
epochs_max = 50  # 修改: 50轮训练
adam_lr = 2e-4  # Learning rate for the Adam optimizer
eta_min = 1e-5  # Minimum learning rate for the scheduler
batch_size = 4  # 修改: 尝试batch_size=4，如OOM则改为2
input_image_reshape = (256, 256)  # 保持256x256
foreground_class = 1  # 1 for binary segmentation


# ----------------------------
# Define a custom dataset class for the CamVid dataset
# ----------------------------
class Dataset(BaseDataset):
    """
    A custom dataset class for binary segmentation tasks.
    """

    def __init__(
        self,
        images_dir,
        masks_dir,
        input_image_reshape=(256, 256),
        foreground_class=1,
        augmentation=None,
    ):
        self.ids = os.listdir(images_dir)
        self.images_filepaths = [
            os.path.join(images_dir, image_id) for image_id in self.ids
        ]
        self.masks_filepaths = [
            os.path.join(masks_dir, image_id) for image_id in self.ids
        ]

        self.input_image_reshape = input_image_reshape
        self.foreground_class = foreground_class
        self.augmentation = augmentation

    def __getitem__(self, i):
        # Read the image
        image = cv2.imread(
            self.images_filepaths[i], cv2.IMREAD_GRAYSCALE
        )
        image = np.expand_dims(image, axis=-1)
        image = cv2.resize(image, self.input_image_reshape)

        # Read the mask in grayscale mode
        mask = cv2.imread(self.masks_filepaths[i], 0)
        mask_remap = np.where(mask == self.foreground_class, 1, 0).astype(np.uint8)
        mask_remap = cv2.resize(mask_remap, self.input_image_reshape)

        if self.augmentation:
            sample = self.augmentation(image=image, mask=mask_remap)
            image, mask_remap = sample["image"], sample["mask"]

        # Convert to PyTorch tensors
        if image.ndim == 2:
            image = np.expand_dims(image, axis=-1)

        image = torch.tensor(image).float().permute(2, 0, 1) / 255.0
        mask_remap = torch.tensor(mask_remap).long()

        return image, mask_remap

    def __len__(self):
        return len(self.ids)


class CamVidPSPNetModel(torch.nn.Module):
    """
    A PyTorch model for binary segmentation using PSPNet (SMP).
    """

    def __init__(self, encoder_name='resnet34', in_channels=3, out_classes=1, **kwargs):
        super().__init__()
        # ImageNet normalization parameters
        self.mean = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1).to(device)
        self.std = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1).to(device)
        
        # Create PSPNet model
        self.model = smp.create_model(
            "PSPNet",
            encoder_name=encoder_name,
            encoder_weights="imagenet",
            encoder_depth=3,  # PSPNet特有参数
            psp_out_channels=512,  # PSPNet特有参数
            psp_dropout=0.2,  # PSPNet特有参数
            in_channels=in_channels,
            classes=out_classes,
            upsampling=8,  # PSPNet特有参数
            **kwargs,
        )

    def forward(self, image):
        image = (image - self.mean) / self.std
        mask = self.model(image)
        return mask


def visualize(output_dir, image_filename, **images):
    """Plot images in one row."""
    n = len(images)
    plt.figure(figsize=(16, 5))
    for i, (name, image) in enumerate(images.items()):
        plt.subplot(1, n, i + 1)
        plt.xticks([])
        plt.yticks([])
        plt.title(" ".join(name.split("_")).title())
        plt.imshow(image)
    plt.savefig(os.path.join(output_dir, image_filename))
    plt.close()
    logging.info(f"Saved visualization: {image_filename}")


def train_and_evaluate_one_epoch(
    model, train_dataloader, valid_dataloader, optimizer, scheduler, loss_fn, device
):
    model.train()
    train_loss = 0
    for batch in tqdm(train_dataloader, desc="Training"):
        images, masks = batch
        images, masks = images.to(device), masks.to(device)

        optimizer.zero_grad()
        outputs = model(images)

        loss = loss_fn(outputs, masks)
        loss.backward()
        optimizer.step()

        train_loss += loss.item()

    scheduler.step()
    avg_train_loss = train_loss / len(train_dataloader)

    model.eval()
    val_loss = 0
    with torch.inference_mode():
        for batch in tqdm(valid_dataloader, desc="Evaluating"):
            images, masks = batch
            images, masks = images.to(device), masks.to(device)

            outputs = model(images)
            loss = loss_fn(outputs, masks)

            val_loss += loss.item()

    avg_val_loss = val_loss / len(valid_dataloader)
    return avg_train_loss, avg_val_loss


def train_model(
    model,
    train_dataloader,
    valid_dataloader,
    optimizer,
    scheduler,
    loss_fn,
    device,
    epochs,
):
    train_losses = []
    val_losses = []
    best_val_loss = float('inf')

    for epoch in range(epochs):
        avg_train_loss, avg_val_loss = train_and_evaluate_one_epoch(
            model,
            train_dataloader,
            valid_dataloader,
            optimizer,
            scheduler,
            loss_fn,
            device,
        )
        train_losses.append(avg_train_loss)
        val_losses.append(avg_val_loss)

        logging.info(
            f"Epoch {epoch + 1}/{epochs}, Training Loss: {avg_train_loss:.4f}, Validation Loss: {avg_val_loss:.4f}"
        )
        
        # Save best model
        if avg_val_loss < best_val_loss:
            best_val_loss = avg_val_loss
            checkpoint_path = os.path.join(checkpoint_dir, "best_model.pth")
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'train_loss': avg_train_loss,
                'val_loss': avg_val_loss,
            }, checkpoint_path)
            logging.info(f"Saved best model with val_loss={avg_val_loss:.4f}")

    history = {
        "train_losses": train_losses,
        "val_losses": val_losses,
    }
    return history


def test_model(model, output_dir, test_dataloader, loss_fn, device):
    model.eval()
    test_loss = 0
    tp, fp, fn, tn = 0, 0, 0, 0
    sample_count = 0
    
    with torch.inference_mode():
        for batch in tqdm(test_dataloader, desc="Testing"):
            images, masks = batch
            images, masks = images.to(device), masks.to(device)

            outputs = model(images)
            loss = loss_fn(outputs, masks)

            # 只可视化第一个batch的前3个样本
            if sample_count < 3:
                for i, output in enumerate(outputs):
                    if sample_count >= 3:
                        break
                    input_img = images[i].cpu().numpy().transpose(1, 2, 0)
                    output_mask = output.squeeze().cpu().numpy()

                    visualize(
                        output_dir,
                        f"pspnet_test_result_{sample_count}.png",
                        input_image=input_img,
                        output_mask=output_mask,
                        binary_mask=output_mask > 0.5,
                    )
                    sample_count += 1

            test_loss += loss.item()

            prob_mask = outputs.sigmoid().squeeze(1)
            pred_mask = (prob_mask > 0.5).long()
            batch_tp, batch_fp, batch_fn, batch_tn = smp.metrics.get_stats(
                pred_mask, masks, mode="binary"
            )
            tp += batch_tp.sum().item()
            fp += batch_fp.sum().item()
            fn += batch_fn.sum().item()
            tn += batch_tn.sum().item()

        test_loss_mean = test_loss / len(test_dataloader)
        logging.info(f"Test Loss: {test_loss_mean:.4f}")

    iou_score = smp.metrics.iou_score(
        torch.tensor([tp]),
        torch.tensor([fp]),
        torch.tensor([fn]),
        torch.tensor([tn]),
        reduction="micro",
    )

    return test_loss_mean, iou_score.item()


# ----------------------------
# Main Execution
# ----------------------------
if __name__ == "__main__":
    # Define the data directories and create the datasets
    x_train_dir = os.path.join(data_dir, "CamVid", "train")
    y_train_dir = os.path.join(data_dir, "CamVid", "trainannot")

    x_val_dir = os.path.join(data_dir, "CamVid", "val")
    y_val_dir = os.path.join(data_dir, "CamVid", "valannot")

    x_test_dir = os.path.join(data_dir, "CamVid", "test")
    y_test_dir = os.path.join(data_dir, "CamVid", "testannot")

    train_dataset = Dataset(
        x_train_dir,
        y_train_dir,
        input_image_reshape=input_image_reshape,
        foreground_class=foreground_class,
    )
    valid_dataset = Dataset(
        x_val_dir,
        y_val_dir,
        input_image_reshape=input_image_reshape,
        foreground_class=foreground_class,
    )
    test_dataset = Dataset(
        x_test_dir,
        y_test_dir,
        input_image_reshape=input_image_reshape,
        foreground_class=foreground_class,
    )

    image, mask = train_dataset[0]
    logging.info(f"Unique values in mask: {np.unique(mask)}")
    logging.info(f"Image shape: {image.shape}")
    logging.info(f"Mask shape: {mask.shape}")

    # Create the dataloaders
    logging.info(f"Train size: {len(train_dataset)}")
    logging.info(f"Valid size: {len(valid_dataset)}")
    logging.info(f"Test size: {len(test_dataset)}")

    train_dataloader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    valid_dataloader = DataLoader(valid_dataset, batch_size=batch_size, shuffle=False)
    test_dataloader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

    # Visualize and save samples
    sample = train_dataset[0]
    visualize(
        output_dir,
        "pspnet_train_sample.png",
        train_image=sample[0].numpy().transpose(1, 2, 0),
        train_mask=sample[1].squeeze(),
    )

    sample = valid_dataset[0]
    visualize(
        output_dir,
        "pspnet_validation_sample.png",
        validation_image=sample[0].numpy().transpose(1, 2, 0),
        validation_mask=sample[1].squeeze(),
    )

    sample = test_dataset[0]
    visualize(
        output_dir,
        "pspnet_test_sample.png",
        test_image=sample[0].numpy().transpose(1, 2, 0),
        test_mask=sample[1].squeeze(),
    )

    # Create and train the model
    max_iter = epochs_max * len(train_dataloader)

    logging.info("Creating PSPNet model...")
    model = CamVidPSPNetModel(
        encoder_name='resnet34',
        in_channels=3,
        out_classes=1,
    )
    model = model.to(device)
    
    # Print model info
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    logging.info(f"Total parameters: {total_params:,}")
    logging.info(f"Trainable parameters: {trainable_params:,}")

    optimizer = torch.optim.Adam(model.parameters(), lr=adam_lr)
    scheduler = lr_scheduler.CosineAnnealingLR(optimizer, T_max=max_iter, eta_min=eta_min)
    loss_fn = smp.losses.DiceLoss(smp.losses.BINARY_MODE, from_logits=True)

    logging.info("=" * 60)
    logging.info("Starting PSPNet training...")
    logging.info(f"Epochs: {epochs_max}, Batch size: {batch_size}, Input size: {input_image_reshape}")
    logging.info(f"Device: {device}")
    logging.info(f"Output dir: {output_dir}")
    logging.info(f"Checkpoint dir: {checkpoint_dir}")
    logging.info("=" * 60)

    try:
        history = train_model(
            model,
            train_dataloader,
            valid_dataloader,
            optimizer,
            scheduler,
            loss_fn,
            device,
            epochs_max,
        )

        # Visualize the training and validation losses
        plt.figure(figsize=(10, 5))
        plt.plot(history["train_losses"], label="Train Loss")
        plt.plot(history["val_losses"], label="Validation Loss")
        plt.xlabel("Epochs")
        plt.ylabel("Loss")
        plt.title("PSPNet Training and Validation Losses")
        plt.legend()
        plt.savefig(os.path.join(output_dir, "pspnet_train_val_losses.png"))
        plt.close()
        logging.info("Saved pspnet_train_val_losses.png")

        # Evaluate the model
        logging.info("=" * 60)
        logging.info("Starting evaluation on test set...")
        logging.info("=" * 60)
        
        test_loss, iou_score = test_model(model, output_dir, test_dataloader, loss_fn, device)

        logging.info("=" * 60)
        logging.info(f"Final Results:")
        logging.info(f"Test Loss: {test_loss:.4f}")
        logging.info(f"IoU Score: {iou_score:.4f}")
        logging.info(f"The output masks are saved in {output_dir}.")
        logging.info(f"The best model checkpoint is saved in {checkpoint_dir}.")
        logging.info("=" * 60)
        
        # Save final model
        final_checkpoint_path = os.path.join(checkpoint_dir, "final_model.pth")
        torch.save({
            'epoch': epochs_max,
            'model_state_dict': model.state_dict(),
            'optimizer_state_dict': optimizer.state_dict(),
            'history': history,
            'test_loss': test_loss,
            'test_iou': iou_score,
        }, final_checkpoint_path)
        logging.info(f"Saved final model to {final_checkpoint_path}")
        
    except RuntimeError as e:
        if "out of memory" in str(e).lower():
            logging.error("=" * 60)
            logging.error("OOM Error! GPU显存不足。")
            logging.error("建议: 将 batch_size 从 4 改为 2 后重新运行")
            logging.error("=" * 60)
            raise
        else:
            raise
