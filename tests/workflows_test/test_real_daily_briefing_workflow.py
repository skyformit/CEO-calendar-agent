from src.workflows.daily_briefing_workflow import (
    DailyBriefingWorkflow,
)


def test_real_daily_briefing_workflow():

    workflow = DailyBriefingWorkflow()

    briefing = workflow.run()

    print("\n" + "=" * 80)
    print("REAL DAILY BRIEFING WORKFLOW")
    print("=" * 80)

    print(f"Date: {briefing.briefing_date}")
    print(f"Meetings: {briefing.total_meetings}")
    print(f"Conflicts: {briefing.conflict_count}")

    print("\nSummary:")
    print(briefing.summary)

    print("\nRecommendations:")

    for recommendation in briefing.recommendations:
        print(
            f" - {recommendation}"
        )

    


    assert briefing is not None