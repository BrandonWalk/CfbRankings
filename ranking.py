import csv
import re
from functools import cache

teams = []
rank_pattern = r"^\(.*?\)"
records: dict = {}

with open('games.csv', mode='r', newline='') as file:
    csv_reader = csv.reader(file)
    rows = []
    for row in csv_reader:
        rows.append(row)
        if row[0] == "Rk":
            continue
        if row[6] == "":
            continue
        winning_team = re.sub(rank_pattern, "", row[5]).lstrip(" ")
        row[5] = winning_team
        losing_team = re.sub(rank_pattern, "", row[8]).lstrip(" ")
        row[7] = losing_team
        if winning_team not in teams:
            teams.append(winning_team)
        if losing_team not in teams:
            teams.append(losing_team)
        if winning_team not in records:
            records[winning_team] = {}
            records[winning_team]["wins"] = 0
            records[winning_team]["losses"] = 0
        if losing_team not in records:
            records[losing_team] = {}
            records[losing_team]["wins"] = 0
            records[losing_team]["losses"] = 0
        if winning_team in records:
            records[winning_team]["wins"] += 1
        if losing_team in records:
            records[losing_team]["losses"] += 1

# print(records)

teams = ['Indiana', 'Ohio State', 'Texas A&M', 'Georgia', 'Oregon', 'Mississippi', 'Texas Tech', 'James Madison', 'Brigham Young', 'Alabama', 'Utah', 'Vanderbilt', 'Miami (FL)', 'Notre Dame', 'Oklahoma', 'Georgia Tech', 'North Texas', 'Michigan', 'Tennessee', 'Nevada-Las Vegas', 'Houston', 'Texas', 'Missouri', 'Virginia', 'San Diego State', 'Southern California', 'Southern Methodist', 'Louisiana State', 'Arizona State', 'South Florida', 'Tulane', 'Western Kentucky', 'Connecticut', 'Navy', 'Cincinnati', 'Wake Forest', 'Kennesaw State', 'Arizona', 'Iowa State', 'Pittsburgh', 'Memphis', 'Washington', 'Boise State', 'Illinois', 'Old Dominion', 'Iowa', 'Fresno State', 'Troy', 'Toledo', 'East Carolina', 'Clemson', 'Louisville', 'Western Michigan', 'Ohio', 'New Mexico', 'Nebraska', 'Florida State', 'Texas Christian', 'Florida International', 'Penn State', 'Northwestern', 'Southern Mississippi', 'Louisiana Tech', 'Missouri State', 'Jacksonville State', 'Hawaii', 'Central Michigan', 'Army', 'Tarleton State', 'Temple', 'Kentucky', 'Bryant', 'Texas-San Antonio', 'North Carolina State', 'Long Island', 'Duke', 'Miami (OH)', 'Georgia Southern', 'Utah State', 'Central Florida', 'Arkansas State', 'Coastal Carolina', 'Rice', 'Austin Peay', 'Minnesota', 'California', 'Alabama State', 'Stephen F. Austin', 'Auburn', 'Central Connecticut State', 'Delaware State', 'Bucknell', 'Chattanooga', 'Kansas State', 'Central Arkansas', 'Northern Arizona', 'Alabama A&M', 'Arkansas-Pine Bluff', 'Stony Brook', 'Virginia Military Institute', 'Southeast Missouri State', 'Albany', 'Lamar', 'Holy Cross', 'South Dakota', 'Elon', 'North Dakota', 'Robert Morris', 'North Alabama', 'Illinois State', 'Fordham', 'Montana State', 'Eastern Washington', 'Texas Southern', 'North Carolina A&T', 'Northern Colorado', 'Florida A&M', 'Sacramento State', 'Grambling State', 'North Carolina Central', 'Southern Illinois', 'Jackson State', 'Howard', 'East Tennessee State', 'Cal Poly', 'Western Carolina', 'California-Davis', 'Northern Iowa', 'Indiana State', 'Colgate', 'New Hampshire', 'Monmouth', 'Southern', 'Towson', 'Youngstown State', 'Alcorn State', 'Houston Baptist', 'Richmond', 'Villanova', 'Prairie View A&M', 'Norfolk State', 'Incarnate Word', 'William & Mary', 'Wofford', 'Rhode Island', 'Citadel', 'Tennessee Tech', 'Eastern Illinois', 'Mercer', 'Furman', 'Wyoming', 'Lindenwood', 'Duquesne', 'Ball State', 'Southeastern Louisiana', 'Campbell', 'Louisiana', 'Gardner-Webb', 'McNeese State', 'Northwestern State', 'South Alabama', 'Morgan State', 'Akron', 'Eastern Kentucky', 'South Carolina State', 'Maryland', 'East Texas A&M', 'Appalachian State', 'Rutgers', 'Baylor', 'Marshall', 'Texas State', 'Idaho State', 'Mississippi State', 'Delaware', 'Samford', 'Nicholls State', 'Bethune-Cookman', 'Murray State', 'Lafayette', 'Abilene Christian', 'St. Francis (PA)', 'Western Illinois', 'Weber State', 'Charleston Southern', 'Wagner', 'Kent State', 'Merrimack', 'Washington State', 'Idaho', 'Portland State', 'Kansas', 'Maine', 'Wisconsin', 'Buffalo', 'North Carolina', 'Tennessee-Martin', 'South Carolina', 'Louisiana-Monroe', 'West Virginia', 'Tulsa', 'Florida Atlantic', 'Alabama-Birmingham', 'UCLA', 'New Mexico State', 'Virginia Tech', 'Eastern Michigan', 'Stanford', 'Air Force', 'Bowling Green', 'Colorado', 'Liberty', 'Florida', 'Northern Illinois', 'Texas-El Paso', 'Michigan State', 'Middle Tennessee State', 'San Jose State', 'Nevada', 'Oregon State', 'Syracuse', 'Georgia State', 'Purdue', 'Sam Houston', 'Charlotte', 'Boston College', 'Colorado State', 'Arkansas', 'Oklahoma State', 'Massachusetts']


def get_ranking_score(teams: list, winner: str, loser: str) -> int:
    winner_rank, loser_rank = 0, 0
    for rank, team in enumerate(teams):
        if winner == team:
            winner_rank = rank + 1
        elif loser == team:
            loser_rank = rank + 1
        if winner_rank!=0 and loser_rank!=0:
            break
    return loser_rank-winner_rank


def get_ultimate_score(games: list, teams: list) -> int:
    ultimate_score = 0
    for game in games:
        ultimate_score += get_ranking_score(teams, game[5], game[8])
    return ultimate_score

#maximize ultimate_score
def rank_teams(games: list, teams: list) -> list:
    for i, team in enumerate(teams):
        for j, swap_team in enumerate(teams):
            if i == j:
                continue
            current_score = get_ultimate_score(games, teams)
            new_ranks = teams.copy()
            new_ranks[i], new_ranks[j] = teams[j], teams[i]
            new_ranks_score = get_ultimate_score(games, new_ranks)
            if new_ranks_score>current_score:
                teams = new_ranks
        if i%10==0:
            input("Pause to see current ranks")
            print(current_score, teams)

for i, team in enumerate(teams):
    if records[team]["wins"] + records[team]["losses"] > 3:
        print(f"{i+1}. {team}, {records[team]["wins"]}-{records[team]["losses"]}")