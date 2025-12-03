import flet as ft
import requests
import os  # Cloud එකේ Port එක ගන්න මේක අත්‍යවශ්‍යයි

# --- CONFIGURATION ---
YOUR_EMAIL = "reachto.sparkmethod@gmail.com"

# --- GAME DATA ---
games_data = {
    "stressed": {
        "text": "මනස සැහැල්ලු කරගන්න මේවා උදව් වෙයි:",
        "emoji": "🤯",
        "games": [
            {"title": "2048", "desc": "සරල ඉලක්කම් එකතු කිරීමක්", "url": "https://play2048.co/"},
            {"title": "Fluid Sim", "desc": "වර්ණවත් දියර රටා මවන්න", "url": "https://paveldogreat.github.io/WebGL-Fluid-Simulation/"}
        ]
    },
    "bored": {
        "text": "කම්මැලිකම යන්නත් එක්ක පොඩි ගේම් එකක්:",
        "emoji": "🥱",
        "games": [
            {"title": "Dino Run", "desc": "නෙට් නැති දුවන ඩයිනෝසෝරයා", "url": "https://chromedino.com/"},
            {"title": "Pac-Man", "desc": "පැරණි නමුත් සුපිරි", "url": "https://freepacman.org/"}
        ]
    },
    "angry": {
        "text": "කේන්තිය පිට කරන්න:",
        "emoji": "😡",
        "games": [
            {"title": "Smash Hit", "desc": "වීදුරු බිඳෙන්න ගහන්න", "url": "https://smashhit.online/"},
            {"title": "Quick Draw", "desc": "AI එක්ක චිත්‍ර අඳින්න", "url": "https://quickdraw.withgoogle.com/"}
        ]
    },
    "chill": {
        "text": "තවත් රිලැක්ස් වෙන්න:",
        "emoji": "😌",
        "games": [
            {"title": "Little Alchemy 2", "desc": "ලෝකය නිර්මාණය කරන්න", "url": "https://littlealchemy2.com/"},
            {"title": "Wikipedia Random", "desc": "අහඹු ලිපියක් කියවන්න", "url": "https://en.wikipedia.org/wiki/Special:Random"}
        ]
    }
}

def main(page: ft.Page):
    page.title = "Mood Fixer | Spark Method"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = "#0f172a"

    # --- FUNCTIONS ---

    def open_url(e):
        page.launch_url(e.control.data)

    def send_to_email(e):
        user_need = lead_input.value
        user_contact = contact_input.value

        if not user_need or not user_contact:
            lead_input.error_text = "විස්තරය සහ ඔබේ contact එක අවශ්‍යයි."
            page.update()
            return

        send_btn.text = "Sending..."
        send_btn.disabled = True
        page.update()

        try:
            response = requests.post(
                f"https://formsubmit.co/{YOUR_EMAIL}",
                data={
                    "Message": user_need,
                    "Contact_Info": user_contact,
                    "_subject": "New Spark Method Lead!"
                }
            )

            if response.status_code == 200:
                lead_input.value = ""
                contact_input.value = ""
                lead_input.error_text = None
                
                dlg = ft.AlertDialog(
                    title=ft.Text("සාර්ථකයි!"),
                    content=ft.Text("ඔබේ පණිවිඩය අපට ලැබුණා. ස්තූතියි!"),
                )
                page.overlay.append(dlg)
                dlg.open = True
                page.update()
            else:
                lead_input.error_text = "පොඩි දෝෂයක්. කරුණාකර නැවත උත්සාහ කරන්න."

        except:
            lead_input.error_text = "Network Error. Connection එක බලන්න."

        send_btn.text = "📩 අපට එවන්න"
        send_btn.disabled = False
        page.update()

    def show_home(e=None):
        page.clean()
        page.add(home_view)
        page.update()

    def show_results(mood_key):
        data = games_data[mood_key]
        game_cards = []
        for game in data["games"]:
            card = ft.Container(
                content=ft.Row([
                    ft.Column([
                        ft.Text(game["title"], weight=ft.FontWeight.BOLD, size=16),
                        ft.Text(game["desc"], size=12, color=ft.Colors.GREY_400),
                    ], expand=True),
                    ft.Icon(ft.Icons.PLAY_ARROW_ROUNDED, color="#3b82f6")
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                padding=15,
                bgcolor=ft.Colors.with_opacity(0.1, "#3b82f6"),
                border=ft.border.only(left=ft.BorderSide(4, "#3b82f6")),
                border_radius=10,
                on_click=open_url,
                data=game["url"],
            )
            game_cards.append(card)

        results_view = ft.Container(
            content=ft.Column([
                ft.Text(f"Recommended for You {data['emoji']}", size=20, weight=ft.FontWeight.BOLD, color="#3b82f6"),
                ft.Text(data['text'], size=14, color=ft.Colors.GREY_300),
                ft.Divider(color="transparent", height=10),
                *game_cards,
                ft.Divider(color="transparent", height=20),
                ft.ElevatedButton("Back to Moods", on_click=show_home, color="white", bgcolor=ft.Colors.GREY_800),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=30,
            bgcolor="#1e293b",
            border_radius=20,
            width=400,
        )
        page.clean()
        page.add(results_view)
        page.update()

    # --- UI COMPONENTS ---
    header = ft.Column([
        ft.Text("Mood Fixer", size=28, weight=ft.FontWeight.BOLD, color="#3b82f6"),
        ft.Text("දැන් දැනෙන විදිය තෝරන්න...", size=14, color=ft.Colors.GREY_400),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    def create_mood_btn(text, emoji, key):
        return ft.Container(
            content=ft.Column([ft.Text(emoji, size=30), ft.Text(text, weight=ft.FontWeight.BOLD)], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=20,
            bgcolor=ft.Colors.BLUE_GREY_900,
            border_radius=15,
            width=140,
            height=100,
            on_click=lambda e: show_results(key),
        )

    grid = ft.Row([
        ft.Column([create_mood_btn("Stress", "🤯", "stressed"), create_mood_btn("Bored", "🥱", "bored")]),
        ft.Column([create_mood_btn("Angry", "😡", "angry"), create_mood_btn("Chill", "😌", "chill")])
    ], alignment=ft.MainAxisAlignment.CENTER, spacing=15)

    lead_input = ft.TextField(hint_text="ඔබට අවශ්‍ය දේ...", text_size=12, multiline=True, min_lines=2, bgcolor="#0f172a", border_radius=10)
    contact_input = ft.TextField(hint_text="ඔබේ Email හෝ Phone අංකය...", text_size=12, bgcolor="#0f172a", border_radius=10)

    send_btn = ft.ElevatedButton(
        "📩 අපට එවන්න", 
        icon=ft.Icons.EMAIL, 
        bgcolor="#3b82f6", 
        color="white",
        width=300,
        on_click=send_to_email
    )

    lead_section = ft.Container(
        content=ft.Column([
            ft.Divider(color=ft.Colors.BLUE_GREY_800),
            ft.Text("අපව සම්බන්ධ කරගන්න:", size=12, weight=ft.FontWeight.BOLD, color="#3b82f6"),
            lead_input,
            contact_input,
            send_btn
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        margin=ft.margin.only(top=30)
    )

    footer = ft.Container(content=ft.Text("Spark Method Foundation", size=10, color=ft.Colors.GREY_600), margin=ft.margin.only(top=20))

    home_view = ft.Container(
        content=ft.Column([header, ft.Divider(color="transparent", height=20), grid, lead_section, footer], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=30, bgcolor="#1e293b", border_radius=20, width=400, border=ft.border.all(1, ft.Colors.BLUE_GREY_800)
    )

    page.add(home_view)

# --- CLOUD DEPLOYMENT CONFIGURATION ---
if __name__ == "__main__":
    # Render හෝ Koyeb වගේ Cloud වලින් දෙන Port එක මෙතනින් ගන්නවා
    # එහෙම දුන්නේ නැත්නම් (ඔයාගේ මැෂින් එකේදි) 5000 පාවිච්චි කරනවා
    port = int(os.environ.get("PORT", 5000))
    
    # '0.0.0.0' දැම්මම ඕනම තැනක ඉඳන් Access කරන්න පුළුවන්
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, host="0.0.0.0", port=port)
