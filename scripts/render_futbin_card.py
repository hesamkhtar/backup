import sys
import os
import subprocess

def render_clean_trading_card(player_data, output_png_path):
    name = player_data.get("name", "Player Name")
    rating = player_data.get("rating", 85)
    position = player_data.get("position", "ST")
    club = player_data.get("club", "Club")
    nation = player_data.get("nation", "Norway")
    price = player_data.get("price", "2,500")
    trend_pct = player_data.get("trend_pct", "+4.17%")
    trend_val = player_data.get("trend_val", "+100")
    price_range = player_data.get("price_range", "700 - 10,000")
    card_img = player_data.get("card_img", "")
    target_1 = player_data.get("target_1", "3,600")
    target_2 = player_data.get("target_2", "4,200")
    
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
  body {{ 
    background: #0d131f; 
    color: #ffffff; 
    width: 440px; 
    padding: 16px; 
    margin: 0 auto;
  }}
  
  .card-frame {{
    background: linear-gradient(145deg, #162032 0%, #111827 100%);
    border-radius: 16px;
    border: 1px solid #23354f;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
    padding: 16px;
    overflow: hidden;
  }}
  
  /* Top Title Bar */
  .title-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 12px;
    border-bottom: 1px solid #1e2d42;
    margin-bottom: 14px;
  }}
  .player-info {{
    display: flex;
    flex-direction: column;
  }}
  .player-name {{
    font-size: 20px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.3px;
  }}
  .player-sub {{
    font-size: 12px;
    color: #8fa0b8;
    margin-top: 2px;
  }}
  .rating-badge {{
    background: #00d586;
    color: #0d131f;
    font-size: 15px;
    font-weight: 900;
    padding: 4px 10px;
    border-radius: 8px;
  }}
  
  /* Content Split */
  .main-split {{
    display: flex;
    gap: 16px;
    align-items: center;
  }}
  
  .card-col {{
    flex: 0 0 160px;
    display: flex;
    justify-content: center;
  }}
  .card-img {{
    width: 160px;
    height: auto;
    max-height: 220px;
    object-fit: contain;
    filter: drop-shadow(0 6px 12px rgba(0,0,0,0.5));
  }}
  
  .market-col {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}
  
  .platform-tag {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 700;
    color: #8fa0b8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}
  .platform-dot {{
    width: 7px;
    height: 7px;
    background: #0070d1;
    border-radius: 50%;
  }}
  
  .price-box {{
    margin: 8px 0;
  }}
  .price-label {{
    font-size: 11px;
    font-weight: 700;
    color: #00d586;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}
  .price-val {{
    font-size: 32px;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.1;
    display: flex;
    align-items: baseline;
    gap: 6px;
  }}
  .coins-unit {{
    font-size: 13px;
    color: #ffd700;
    font-weight: 800;
  }}
  
  .trend-pill {{
    display: inline-flex;
    align-items: center;
    gap: 4px;
    background: rgba(0, 213, 134, 0.12);
    border: 1px solid rgba(0, 213, 134, 0.3);
    color: #00d586;
    padding: 3px 8px;
    border-radius: 6px;
    font-size: 11px;
    font-weight: 700;
    width: fit-content;
    margin-bottom: 10px;
  }}
  
  .stats-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
    background: #0d1522;
    padding: 8px 10px;
    border-radius: 8px;
    border: 1px solid #1a273b;
    font-size: 11px;
  }}
  .stat-item {{
    display: flex;
    justify-content: space-between;
    color: #8fa0b8;
  }}
  .stat-item b {{
    color: #ffffff;
  }}
  
  /* Price Chart */
  .chart-box {{
    margin-top: 14px;
    background: #0d1522;
    border-radius: 10px;
    border: 1px solid #1a273b;
    padding: 10px 12px;
  }}
  .chart-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
    font-size: 11px;
    font-weight: 700;
    color: #8fa0b8;
  }}
  .chart-header span:last-child {{
    color: #00d586;
  }}
  
  .chart-svg {{
    width: 100%;
    height: 70px;
  }}
</style>
</head>
<body>

  <div class="card-frame">
    <!-- Header -->
    <div class="title-bar">
      <div class="player-info">
        <div class="player-name">{name}</div>
        <div class="player-sub">{position} • {club} • {nation}</div>
      </div>
      <div class="rating-badge">{rating} OVR</div>
    </div>
    
    <!-- Main Info Split -->
    <div class="main-split">
      <div class="card-col">
        <img src="{card_img}" class="card-img" />
      </div>
      
      <div class="market-col">
        <div class="platform-tag">
          <span class="platform-dot"></span> PlayStation & Xbox Market
        </div>
        
        <div class="price-box">
          <div class="price-label">Current Lowest BIN</div>
          <div class="price-val">{price} <span class="coins-unit">COINS</span></div>
        </div>
        
        <div class="trend-pill">
          <span>▲</span> Trend: {trend_pct} ({trend_val})
        </div>
        
        <div class="stats-grid">
          <div class="stat-item">Range: <b>{price_range}</b></div>
          <div class="stat-item">Target 1: <b style="color:#00d586;">{target_1}</b></div>
          <div class="stat-item">Weak Foot: <b>4 ★</b></div>
          <div class="stat-item">Target 2: <b style="color:#00d586;">{target_2}</b></div>
        </div>
      </div>
    </div>
    
    <!-- Chart -->
    <div class="chart-box">
      <div class="chart-header">
        <span>FUTBIN 14-DAY PRICE TREND</span>
        <span>SUPPORT FLOOR: {price}</span>
      </div>
      <svg class="chart-svg" viewBox="0 0 380 70">
        <defs>
          <linearGradient id="chartGrad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" style="stop-color:#00d586;stop-opacity:0.35" />
            <stop offset="100%" style="stop-color:#00d586;stop-opacity:0.0" />
          </linearGradient>
        </defs>
        <path d="M 10 50 Q 80 15, 160 30 T 280 15 T 370 42 L 370 70 L 10 70 Z" fill="url(#chartGrad)" />
        <path d="M 10 50 Q 80 15, 160 30 T 280 15 T 370 42" fill="none" stroke="#00d586" stroke-width="2.5" stroke-linecap="round" />
        <circle cx="370" cy="42" r="4.5" fill="#00d586" />
        <text x="325" y="34" fill="#00d586" font-size="11" font-weight="bold">{price}</text>
      </svg>
    </div>
  </div>

</body>
</html>"""
    
    html_path = "/tmp/clean_card_render.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    chrome_cmd = f"/root/.hermes/tools/chromium-1208/chrome-linux64/chrome --headless --no-sandbox --hide-scrollbars --screenshot={output_png_path} --window-size=450,490 {html_path}"
    subprocess.run(chrome_cmd, shell=True, capture_output=True)
    return os.path.exists(output_png_path)

if __name__ == "__main__":
    player = {
        "name": "Ada Hegerberg",
        "rating": 85,
        "position": "ST",
        "club": "Olympique Lyonnais",
        "nation": "Norway",
        "price": "2,500",
        "trend_pct": "+4.17%",
        "trend_val": "+100",
        "price_range": "700 - 10,000",
        "target_1": "3,600",
        "target_2": "4,200",
        "card_img": "https://game-assets.fut.gg/cdn-cgi/image/quality=85,width=300,format=auto/2027/player-item/27-227310.020fd2550b7e575efd98e1779cc0c4c4afff3b90cb45133faf89a5c88f2c4e45.webp"
    }
    out = "/root/.hermes/cache/futbin_clean_hegerberg.png"
    render_clean_trading_card(player, out)
    print("Clean card rendered at:", out)
