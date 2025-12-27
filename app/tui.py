# # from bandcamp.app.player import BandcampPlayer


# # def start_cli():
# #     print("\n🎵 Bandcamp Web Automation Music Player 🎵")
# #     print("Type 'help' to see available commands.\n")

# #     player = BandcampPlayer(headless=False)

# #     try:
# #         while True:
# #             command = input(">> ").strip().lower()

# #             if command == "help":
# #                 print("""
# # Available commands:
# #  play            - Play / Pause music
# #  tracks          - Show loaded tracks
# #  more            - Load more tracks
# #  exit            - Exit player
# # """)

# #             elif command == "play":
# #                 player.play_pause()
# #                 print("▶ Toggled play / pause")

# #             elif command == "tracks":
# #                 tracks = player.get_tracks()
# #                 for i, track in enumerate(tracks[:10], start=1):
# #                     print(f"{i}. {track.artist} - {track.album} ({track.genre})")

# #             elif command == "more":
# #                 player.load_more_tracks()
# #                 print("➕ Loaded more tracks")

# #             elif command == "exit":
# #                 print("👋 Exiting player...")
# #                 break

# #             else:
# #                 print("❌ Unknown command. Type 'help'.")

# #     finally:
# #         player.close()



# from bandcamp.app.player import BandcampPlayer

# def start_cli():
#     print("\n🎵 Bandcamp Web Automation Music Player 🎵")
#     print("Type 'help' to see available commands.\n")

#     player = BandcampPlayer(headless=True)  # ← MUST be headless

#     while True:
#         try:
#             command = input("> ").strip().lower()
#         except KeyboardInterrupt:
#             print("\nExiting...")
#             break

#         if command == "help":
#             print("""
# Available commands:
#   tracks   - List available tracks
#   play     - Play / pause current track
#   more     - Load more tracks
#   exit     - Exit the player
# """)

#         elif command == "tracks":
#             tracks = player.get_tracks()
#             if not tracks:
#                 print("⚠ No tracks loaded (Bandcamp may have blocked automation).")
#             else:
#                 for i, t in enumerate(tracks, 1):
#                     print(f"{i}. {t}")

#         elif command == "play":
#             player.play_pause()

#         elif command == "more":
#             player.load_more_tracks()

#         elif command == "exit":
#             break

#         else:
#             print("Unknown command. Type 'help'.")

#     player.close()


from bandcamp.app.player import BandcampPlayer


def start_cli():
    print("\n🎵 Bandcamp Web Automation Music Player 🎵")
    print("Type 'help' to see available commands.\n")

    player = BandcampPlayer(headless=True)

    while True:
        command = input("> ").strip().lower()

        if command == "help":
            print("""
Available commands:
  help     - Show this help
  tracks  - List tracks
  play    - Play / pause
  more    - Load more tracks
  exit    - Exit
""")

        elif command == "tracks":
            tracks = player.get_tracks()
            if not tracks:
                print("⚠ No tracks found.")
            else:
                for i, t in enumerate(tracks, 1):
                    print(f"{i}. {t}")

        elif command == "play":
            player.play_pause()

        elif command == "more":
            player.load_more_tracks()

        elif command == "exit":
            break

        else:
            print("Unknown command. Type 'help'.")

    player.close()
