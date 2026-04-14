import os
import webbrowser

html_content = """
<!DOCTYPE html>
<html lang="si">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>සුභ සිංහල හා தமிழ் අලුත් අවුරුද්දක් වේවා</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: "Noto Sans Sinhala", "Iskoola Pota", "Arial", sans-serif;
            min-height: 100vh;
            overflow: hidden;
            background:
                radial-gradient(circle at top right, rgba(255, 215, 0, 0.35), transparent 25%),
                radial-gradient(circle at bottom left, rgba(220, 20, 60, 0.25), transparent 25%),
                linear-gradient(135deg, #7a0c0c 0%, #b22222 25%, #e67e22 60%, #f4c542 100%);
            position: relative;
            color: white;
        }

        .sun {
            position: absolute;
            top: 40px;
            right: 60px;
            width: 130px;
            height: 130px;
            border-radius: 50%;
            background: radial-gradient(circle, #fff7b2 0%, #ffd700 45%, #ffae00 100%);
            box-shadow: 0 0 30px rgba(255, 215, 0, 0.8), 0 0 80px rgba(255, 215, 0, 0.45);
            animation: pulse 3s infinite ease-in-out;
        }

        .sun::before {
            content: "";
            position: absolute;
            inset: -18px;
            border-radius: 50%;
            border: 4px dashed rgba(255,255,255,0.35);
            animation: spin 16s linear infinite;
        }

        .container {
            position: relative;
            z-index: 2;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 30px;
        }

        .card {
            width: min(920px, 95%);
            background: rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.22);
            border-radius: 28px;
            padding: 45px 35px 65px;
            text-align: center;
            box-shadow: 0 20px 60px rgba(0,0,0,0.28);
            animation: fadeUp 1.5s ease;
            position: relative;
        }

        .top-icons {
            display: flex;
            justify-content: center;
            gap: 18px;
            font-size: 34px;
            margin-bottom: 18px;
            animation: floatIcons 3s ease-in-out infinite;
        }

        h1 {
            font-size: 3.1rem;
            line-height: 1.3;
            color: #fff8dc;
            margin-bottom: 14px;
            text-shadow: 0 3px 10px rgba(0,0,0,0.25);
        }

        h2 {
            font-size: 1.5rem;
            color: #fff0f0;
            margin-bottom: 18px;
            font-weight: 600;
        }

        p {
            font-size: 1.15rem;
            line-height: 1.9;
            color: #fffdf7;
            max-width: 760px;
            margin: 0 auto 20px;
        }

        .wishes {
            margin-top: 25px;
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
        }

        .wish-box {
            background: rgba(255,255,255,0.14);
            border: 1px solid rgba(255,255,255,0.18);
            border-radius: 18px;
            padding: 18px;
            font-size: 1rem;
            box-shadow: 0 10px 25px rgba(0,0,0,0.15);
            transition: 0.3s ease;
        }

        .wish-box:hover {
            transform: translateY(-5px) scale(1.02);
            background: rgba(255,255,255,0.18);
        }

        .btn-group {
            margin-top: 30px;
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 14px;
        }

        .btn {
            padding: 14px 26px;
            border-radius: 999px;
            border: none;
            cursor: pointer;
            font-size: 1rem;
            font-weight: 700;
            transition: 0.3s ease;
        }

        .btn-primary {
            background: linear-gradient(135deg, #fff2b0, #ffd54f);
            color: #8b1e1e;
            box-shadow: 0 10px 20px rgba(0,0,0,0.18);
        }

        .btn-secondary {
            background: rgba(255,255,255,0.16);
            color: white;
            border: 1px solid rgba(255,255,255,0.3);
        }

        .btn:hover {
            transform: scale(1.06);
        }

        .footer-text {
            position: absolute;
            right: 25px;
            bottom: 18px;
            font-size: 14px;
            opacity: 0.95;
            color: #fff5d8;
            text-align: right;
        }

        .lamp {
            position: absolute;
            bottom: 30px;
            font-size: 62px;
            animation: swing 4s ease-in-out infinite;
            z-index: 1;
        }

        .lamp.left {
            left: 28px;
        }

        .lamp.right {
            right: 28px;
        }

        .flower {
            position: absolute;
            font-size: 28px;
            opacity: 0.85;
            animation: rise 12s linear infinite;
        }

        .flower:nth-child(1) { left: 7%; bottom: -40px; animation-delay: 0s; }
        .flower:nth-child(2) { left: 18%; bottom: -70px; animation-delay: 2s; }
        .flower:nth-child(3) { left: 30%; bottom: -50px; animation-delay: 4s; }
        .flower:nth-child(4) { left: 52%; bottom: -80px; animation-delay: 1s; }
        .flower:nth-child(5) { left: 70%; bottom: -60px; animation-delay: 3s; }
        .flower:nth-child(6) { left: 86%; bottom: -40px; animation-delay: 5s; }

        @keyframes fadeUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes pulse {
            0%,100% { transform: scale(1); }
            50% { transform: scale(1.08); }
        }

        @keyframes spin {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        @keyframes swing {
            0%,100% { transform: rotate(0deg); }
            50% { transform: rotate(6deg); }
        }

        @keyframes floatIcons {
            0%,100% { transform: translateY(0); }
            50% { transform: translateY(-8px); }
        }

        @keyframes rise {
            0% {
                transform: translateY(0) scale(0.9);
                opacity: 0;
            }
            15% {
                opacity: 0.9;
            }
            85% {
                opacity: 0.8;
            }
            100% {
                transform: translateY(-120vh) scale(1.2);
                opacity: 0;
            }
        }

        @media (max-width: 768px) {
            body {
                overflow-y: auto;
            }

            .sun {
                width: 90px;
                height: 90px;
                top: 25px;
                right: 25px;
            }

            .card {
                padding: 30px 20px 55px;
            }

            h1 {
                font-size: 2rem;
            }

            h2 {
                font-size: 1.1rem;
            }

            p {
                font-size: 1rem;
            }

            .wishes {
                grid-template-columns: 1fr;
            }

            .lamp {
                font-size: 44px;
            }

            .footer-text {
                right: 20px;
                bottom: 15px;
                font-size: 14px;
            }
        }
    </style>
</head>
<body>
    <div class="sun"></div>

    <div class="flower">🌸</div>
    <div class="flower">🌼</div>
    <div class="flower">🌺</div>
    <div class="flower">🌸</div>
    <div class="flower">🌼</div>
    <div class="flower">🌺</div>

    <div class="lamp left">🏮</div>
    <div class="lamp right">🏮</div>

    <div class="container">
        <div class="card">
            <div class="top-icons">🌞 🎉 Sri Lanka 🌺 🪔</div>

            <h1>සුභ සිංහල හා தமிழ் අලුත් අවුරුද්දක් වේවා!</h1>
            <h2>Happy Sinhala & Tamil New Year Celebration</h2>

            <p>
              ඔබටත් ඔබගේ පවුලේ සැමටත් සතුට, සෞභාග්‍යය, සෞඛ්‍යය, සමෘද්ධිය සහ සැනසීම පිරි සුභ අලුත් අවුරුද්දක් වේවා! මේ නව වසර ඔබගේ ජීවිතයට නව බලාපොරොත්තු, නව ආරම්භයන් සහ අලංකාර මතකයන් ගෙන එන්නට මම ප්‍රාර්ථනා කරමි.
            </p>

            <div class="footer-text" id="messageBox">
                Created by Sathin Manitha
            </div>
        </div>
    </div>
</body>
</html>
"""

file_name = "sinhala_new_year_celebration.html"

with open(file_name, "w", encoding="utf-8") as file:
    file.write(html_content)

webbrowser.open("file://" + os.path.realpath(file_name))

print("Web page created successfully:", file_name)