from core.data_sources.sbi_rd_live import fetch_sbi_rd_live
from core.data_sources.hdfc_fd_live import fetch_hdfc_fd_live
from core.data_sources.icici_rd_live import fetch_icici_rd_live

from core.data_sources.cache_manager import (
    is_cache_valid,
    load_cache,
    save_cache
)

def load_live_products():
    all_products = []

    # -----------------------
    # SBI RD (Live + Cache)
    # -----------------------
    try:
        sbi_rd = fetch_sbi_rd_live()
        save_cache("sbi_rd.json", sbi_rd)
        print("✅ SBI RD live data loaded")
        all_products.extend(sbi_rd)

    except Exception as e:
        print(f"⚠️ SBI RD Live fetch failed:, {e}")

        cached = load_cache("sbi_rd.json")
        if cached:
            print("🟡 Using cached SBI RD data")
            all_products.extend(cached)
        else:
            print("🔴 No SBI RD cache available")

# -----------------------
# ICICI RD (Live + Cache)
# -----------------------
#    try:
#       icici_rd = fetch_icici_rd_live()
#        save_cache("icici_rd.json", icici_rd)
#        print("✅ ICICI RD live data loaded")
#        all_products.extend(icici_rd)

#   except Exception as e:
#      print(f"⚠️ ICICI RD live fetch failed: {e}")

#       cached = load_cache("icici_rd.json")
#       if cached:
#           print("🟡 Using cached ICICI RD data")
#           all_products.extend(cached)
#       else:
#           print("🔴 No ICICI RD cache available")

# -----------------------
# Future RD loaders
# (BoB, PNB can be added here safely)
# -----------------------
        
    # -----------------------
    # HDFC FD (Live + Cache)
    # -----------------------
    try:
        hdfc_fd = fetch_hdfc_fd_live()
        save_cache("hdfc_fd.json", hdfc_fd)
        print("✅ HDFC FD live data loaded")
        all_products.extend(hdfc_fd)

    except Exception as e:
        print(f"⚠️ HDFC FD live fetch failed: {e}")

        cached = load_cache("hdfc_fd.json")
        if cached:
            print("🟡 Using cached HDFC FD data")
            all_products.extend(cached)
        else:
            print("🔴 No HDFC FD cache available")

    # -----------------------
    # Mutual Funds (Live + Cache)
    # -----------------------
    from core.data_sources.mf_live import fetch_live_mutual_funds

    try:
        mf_data = fetch_live_mutual_funds()
        save_cache("mutual_funds.json", mf_data)
        print("✅ Mutual Fund live data loaded")
        all_products.extend(mf_data)

    except Exception as e:
        print(f"⚠️ MF live fetch failed: {e}")
        cached = load_cache("mutual_funds.json")
        if cached:
            print("🟡 Using cached MF data")
            all_products.extend(cached)
        else:
            print("🔴 No MF cache available")
