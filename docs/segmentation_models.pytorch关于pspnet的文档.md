 class segmentation_models_pytorch.PSPNet(encoder_name='resnet34', encoder_weights='imagenet', encoder_depth=3, psp_out_channels=512, decoder_use_norm='batchnorm', psp_dropout=0.2, in_channels=3, classes=1, activation=None, upsampling=8, aux_params=None, **kwargs)
[source]

    PSPNet is a fully convolution neural network for image semantic segmentation. Consist of encoder and Spatial Pyramid (decoder). Spatial Pyramid build on top of encoder and does not use “fine-features” (features of high spatial resolution). PSPNet can be used for multiclass segmentation of high resolution images, however it is not good for detecting small objects and producing accurate, pixel-level mask.

    Parameters:

            encoder_name (str) – Name of the classification model that will be used as an encoder (a.k.a backbone) to extract features of different spatial resolution

            encoder_depth (int) – A number of stages used in encoder in range [3, 5]. Each stage generate features two times smaller in spatial dimensions than previous one (e.g. for depth 0 we will have features with shapes [(N, C, H, W),], for depth 1 - [(N, C, H, W), (N, C, H // 2, W // 2)] and so on). Default is 5

            encoder_weights (str | None) – One of None (random initialization), “imagenet” (pre-training on ImageNet) and other pretrained weights (see table with available weights for each encoder_name). For tu- encoders, set to True to download pretrained weights or None for random initialization. The pretrained variant is defined in the encoder name

            psp_out_channels (int) – A number of filters in Spatial Pyramid

            decoder_use_norm (bool | str | Dict[str, Any]) –

            Specifies normalization between Conv2D and activation. Accepts the following types:

                True: Defaults to “batchnorm”.

                False: No normalization (nn.Identity).

                str: Specifies normalization type using default parameters. Available values: “batchnorm”, “identity”, “layernorm”, “instancenorm”, “inplace”.

                dict: Fully customizable normalization settings. Structure: `python {"type": <norm_type>, **kwargs} ` where norm_name corresponds to normalization type (see above), and kwargs are passed directly to the normalization layer as defined in PyTorch documentation.

            Example: `python decoder_use_norm={"type": "layernorm", "eps": 1e-2} `

            psp_dropout (float) – Spatial dropout rate in [0, 1) used in Spatial Pyramid

            in_channels (int) – A number of input channels for the model, default is 3 (RGB images)

            classes (int) – A number of classes for output mask (or you can think as a number of channels of output mask)

            activation (str | Callable | None) – An activation function to apply after the final convolution layer. Available options are “sigmoid”, “softmax”, “logsoftmax”, “tanh”, “identity”, callable and None. Default is None.

            upsampling (int) – Final upsampling factor. Default is 8 to preserve input-output spatial shape identity

            aux_params (dict | None) –

            Dictionary with parameters of the auxiliary output (classification head). Auxiliary output is build on top of encoder if aux_params is not None (default). Supported params:

                classes (int): A number of classes

                pooling (str): One of “max”, “avg”. Default is “avg”

                dropout (float): Dropout factor in [0, 1)

                activation (str): An activation function to apply “sigmoid”/”softmax” (could be None to return logits)

            kwargs (dict[str, Any]) – Arguments passed to the encoder class __init__() function. Applies only to timm models. Keys with None values are pruned before passing.

    Returns:

        PSPNet
    Return type:

        torch.nn.Module

