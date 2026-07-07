import os
import requests

# Combined Master Tracking Registry (CSV Data + All Mobile App Screenshot Holdings)
PORTFOLIO = {
    # ======= SCREENSHOT LIVE HOLDINGS =======
    "RELIANCE.NS": 1176.20,
    "UCOBANK.NS": 28.84,
    "HINDCOPPER.NS": 556.03,
    "IRB.NS": 21.95,
    "JIOFIN.NS": 215.26,
    "BANKINDIA.NS": 124.22,
    "CDSL.NS": 1414.67,
    "EQUITASBNK.NS": 64.97,
    "SILVERBEES.NS": 220.09,
    "GOLDBEES.NS": 113.08,
    "GOLDETF.NS": 121.02,
    "MON100.NS": 268.66,
    "HDFCSILVER.NS": 215.80,
    
    # Live Mutual Funds (Screenshot Data)
    "0P0001BB78.BO": 36.15,   # Motilal Oswal Large and Midcap Fund
    "0P000173FA.BO": 475.70,  # SBI ELSS Tax Saver Fund
    "0P0001A8WW.BO": 50.33,   # Bandhan Small Cap Fund
    "0P0000XW79.BO": 92.12,   # Parag Parikh Flexi Cap Fund
    "0P000160N1.BO": 110.59,  # Motilal Oswal Midcap Fund

    # ======= CSV STATEMENT HOLDINGS =======
    "ALLGLO.NS": 16.08, "ANTHEM.NS": 570.00, "BANBAR.NS": 245.46, "BANMAH.NS": 40.13, 
    "BHARATCOAL.NS": 23.00, "CANBAN.NS": 108.50, "CENBOI.NS": 56.90, "COALINDIA.NS": 502.09, 
    "DEN.NS": 63.68, "EDELWEISS.NS": 80.46, "ENGIND.NS": 208.53, "ZOMATO.NS": 176.74, 
    "GRELTD.NS": 283.45, "GUJMIN.NS": 345.28, "HATHCABLE.NS": 27.03, "HDFBAN.NS": 869.94, 
    "HOTLEE.NS": 38.64, "INDDEV.NS": 66.97, "IDFCBANK.NS": 73.81, "INDOIL.NS": 171.81, 
    "INFRATEL.NS": 216.44, "INFTEC.NS": 1361.96, "ITCLTD.NS": 316.68, "LATENTVIEW.NS": 509.21, 
    "MMTLTD.NS": 78.38, "NETFIN.NS": 86.29, "NHPC.NS": 96.11, "NETFSILVER.NS": 78.05, 
    "NEYLIG.NS": 276.13, "NATTHE.NS": 339.71, "NETFIT.NS": 36.83, "OILNAT.NS": 295.96, 
    "POWERGRID.NS": 281.81, "SBICARD.NS": 817.17, "SJVN.NS": 133.22, "SNOWMAN.NS": 86.38, 
    "SUZLTD.NS": 37.99, "TATPOW.NS": 253.87, "TATIRO.NS": 108.75, "UCOBAN.NS": 49.25, 
    "VASCON.NS": 73.29, "VAML.NS": 22.79, "VISL.NS": 21.64, "SESGOA.NS": 166.79, 
    "VOGL.NS": 68.48, "VEDPOWER.NS": 38.97, "WAAREEENER.NS": 1503.00, "WIPLTD.NS": 211.71
}

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def check_stocks():
    alert_messages = []
    
    for ticker, buy_price in PORTFOLIO.items():
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        
        try:
            response = requests.get(url, headers=headers).json()
            current_price = response['chart']['result'][0]['meta']['regularMarketPrice']
            
            # Calculate personal percentage drop threshold
            drop_percent = ((buy_price - current_price) / buy_price) * 100
            
            if drop_percent >= 10:
                clean_name = ticker.replace('.NS', '').replace('.BO', '')
                alert_messages.append(
                    f"⚠️ *{clean_name}* is down *{drop_percent:.1f}%* below your average cost!\n"
                    f"Current Price: ₹{current_price:.2f} | Your Avg: ₹{buy_price:.2f}"
                )
        except Exception as e:
            # Silently pass over edge items without crashing the script
            print(f"Skipping lookup for {ticker}")

    if alert_messages:
        final_message = "🚨 *Master Portfolio Drop Alert* 🚨\n\n" + "\n\n".join(alert_messages)
        telegram_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        requests.post(telegram_url, data={"chat_id": TELEGRAM_CHAT_ID, "text": final_message, "parse_mode": "Markdown"})

if __name__ == "__main__":
    check_stocks()
