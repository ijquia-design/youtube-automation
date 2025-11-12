from simulator import YouTubeInteractionSimulator

def main():
    """
    Main function to run the YouTube interaction simulator.
    """
    simulator = YouTubeInteractionSimulator()
    try:
        video_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"  # Example URL
        simulator.simulate_view(video_url, min_watch_time=10, max_watch_time=20)
        simulator.simulate_like()
        simulator.simulate_comment("¡Excelente video!")
    finally:
        simulator.quit()

if __name__ == "__main__":
    main()