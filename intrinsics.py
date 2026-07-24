# fisheye intrinsics, use cv2.fisheye.projectPoints
self.cam_intrinsic = np.array([286.70849609375, 0.0, 419.96868896484375, 0.0, 286.5356140136719, 397.55560302734375, 0.0, 0.0, 1.0]).reshape(3,3)
self.camera_distortion = np.array([-0.013302300125360489, 0.05461578071117401, -0.05062609910964966, 0.010092389769852161])
# infra intrinsics
self.cam_intrinsic = np.array([383.60418701171875, 0.0, 319.07183837890625, 0.0, 383.60418701171875, 235.5494842529297, 0.0, 0.0, 1.0]).reshape(3,3)
self.camera_distortion = None
