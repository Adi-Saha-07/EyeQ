import cv2
import config

def draw_corner_box(frame, x1, y1, x2, y2, color, thickness=2, length=20):
    """
    Draws a corner-bracket style bounding box for a futuristic HUD feel.
    """
    # Top-left corner
    cv2.line(frame, (x1, y1), (x1 + length, y1), color, thickness)
    cv2.line(frame, (x1, y1), (x1, y1 + length), color, thickness)
    
    # Top-right corner
    cv2.line(frame, (x2, y1), (x2 - length, y1), color, thickness)
    cv2.line(frame, (x2, y1), (x2, y1 + length), color, thickness)
    
    # Bottom-left corner
    cv2.line(frame, (x1, y2), (x1 + length, y2), color, thickness)
    cv2.line(frame, (x1, y2), (x1, y2 - length), color, thickness)
    
    # Bottom-right corner
    cv2.line(frame, (x2, y2), (x2 - length, y2), color, thickness)
    cv2.line(frame, (x2, y2), (x2, y2 - length), color, thickness)

def draw_detections(frame, detections):
    """
    Overlays cyberpunk-styled bounding boxes and labels on the frame.
    """
    for det in detections:
        x1, y1, x2, y2 = det['box']
        cls_name = det['class_name']
        conf = det['conf']
        
        # Use magenta for people, cyan for everything else to give it a techy vibe
        color = config.COLOR_NEON_MAGENTA if cls_name == 'person' else config.COLOR_NEON_CYAN
        
        # Draw the corner bracket box
        draw_corner_box(frame, x1, y1, x2, y2, color, thickness=2, length=25)
        
        # Draw a thin full box for extra glow effect (alpha blended)
        overlay = frame.copy()
        cv2.rectangle(overlay, (x1, y1), (x2, y2), color, 1)
        cv2.addWeighted(overlay, 0.3, frame, 0.7, 0, frame)
        
        # Label background
        label_text = f"{cls_name.upper()} [{conf:.2f}]"
        (t_w, t_h), _ = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        
        # Prevent drawing outside the frame at the top
        y_bg = max(y1, t_h + 10)
        cv2.rectangle(frame, (x1, y_bg - t_h - 10), (x1 + t_w + 10, y_bg), color, -1)
        
        # Label text (dark text on neon background)
        cv2.putText(frame, label_text, (x1 + 5, y_bg - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, config.COLOR_DARK_BG, 1, cv2.LINE_AA)

def draw_hud(frame, fps, object_count, model_name=config.DEFAULT_MODEL_NAME):
    """
    Draws a futuristic info panel in the top-left corner.
    """
    panel_w = 260
    panel_h = 100
    
    # Create semi-transparent panel
    overlay = frame.copy()
    cv2.rectangle(overlay, (10, 10), (10 + panel_w, 10 + panel_h), config.COLOR_DARK_BG, -1)
    
    # Blend panel
    cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)
    
    # Draw panel borders
    cv2.rectangle(frame, (10, 10), (10 + panel_w, 10 + panel_h), config.COLOR_NEON_CYAN, 1)
    
    # Add neon accent line
    cv2.line(frame, (10, 10), (10 + panel_w, 10), config.COLOR_NEON_MAGENTA, 2)
    
    # Text data
    font = cv2.FONT_HERSHEY_SIMPLEX
    
    # Title
    title = f"EYEQ SCANNER :: {model_name.upper()}"
    cv2.putText(frame, title, (20, 35), font, 0.45, config.COLOR_NEON_CYAN, 1, cv2.LINE_AA)
    cv2.line(frame, (20, 45), (250, 45), config.COLOR_NEON_CYAN, 1)
    
    # FPS
    cv2.putText(frame, f"FPS: {fps:.1f}", (20, 68), font, 0.55, config.COLOR_TEXT, 1, cv2.LINE_AA)
    
    # Object count
    cv2.putText(frame, f"TARGETS: {object_count}", (20, 92), font, 0.55, config.COLOR_TEXT, 1, cv2.LINE_AA)
