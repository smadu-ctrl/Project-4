from reddit_analytics_app import RedditAnalyticsApp


if __name__ == "__main__":
    app = RedditAnalyticsApp(author="Sharon Madu, Yvette Bassacque Mpay")

    # Import & persist data
    app.import_data("sample_posts.csv")
    app.save_state()


    # Analysis
    semester = app.run_semester_analysis()
    weekly = [
        {"question": 5, "news": 2},
        {"question": 6, "news": 4},
    ]

    # Reporting
    app.export_reports(semester)
    print(app.generate_text_summary(semester, weekly))