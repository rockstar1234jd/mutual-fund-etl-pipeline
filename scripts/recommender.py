performance = pd.read_csv(
    "../data/processed/07_scheme_performance_cleaned.csv"
)

def recommend_funds(risk_level):

    if risk_level == "Low":
        return performance[
            performance["risk_grade"]=="Low"
        ][["scheme_name","risk_grade"]]

    elif risk_level == "Moderate":
        return performance[
            performance["risk_grade"]=="Moderate"
        ][["scheme_name","risk_grade"]]

    else:
        return performance[
            performance["risk_grade"].isin(
                ["High","Very High"]
            )
        ][["scheme_name","risk_grade"]]

print(recommend_funds("Low").head())