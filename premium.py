def calculate_premium(base_premium, gst_percent=18):
    gst = base_premium * gst_percent / 100
    total_premium = base_premium + gst
    return total_premium