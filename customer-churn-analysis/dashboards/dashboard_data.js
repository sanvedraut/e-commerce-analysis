const dashboardData = {
  "kpis": {
    "total_customers": 7032,
    "churn_rate": 0.26578498293515357,
    "at_risk_customers": 1746,
    "retention_rate": 0.7342150170648465,
    "estimated_churn_reduction_pct": 0.25,
    "estimated_saved_customers": 436,
    "estimated_annual_savings": 339024.2252559727
  },
  "contract_churn": [
    {
      "Contract": "Month-to-month",
      "Total": 3875,
      "Churned": 1655,
      "ChurnRate": 0.4270967741935484
    },
    {
      "Contract": "One year",
      "Total": 1472,
      "Churned": 166,
      "ChurnRate": 0.11277173913043478
    },
    {
      "Contract": "Two year",
      "Total": 1685,
      "Churned": 48,
      "ChurnRate": 0.028486646884272996
    }
  ],
  "internet_churn": [
    {
      "InternetService": "DSL",
      "Total": 2416,
      "Churned": 459,
      "ChurnRate": 0.18998344370860928
    },
    {
      "InternetService": "Fiber optic",
      "Total": 3096,
      "Churned": 1297,
      "ChurnRate": 0.4189276485788114
    },
    {
      "InternetService": "No",
      "Total": 1520,
      "Churned": 113,
      "ChurnRate": 0.07434210526315789
    }
  ],
  "tenure_churn": [
    {
      "TenureGroup": "0-12m",
      "Total": 2175,
      "Churned": 1037,
      "ChurnRate": 0.4767816091954023
    },
    {
      "TenureGroup": "12-24m",
      "Total": 1024,
      "Churned": 294,
      "ChurnRate": 0.287109375
    },
    {
      "TenureGroup": "24-48m",
      "Total": 1594,
      "Churned": 325,
      "ChurnRate": 0.2038895859473024
    },
    {
      "TenureGroup": "48-72m",
      "Total": 2239,
      "Churned": 213,
      "ChurnRate": 0.09513175524787852
    }
  ],
  "charge_churn": [
    {
      "ChargeGroup": "Very Low",
      "Total": 1416,
      "Churned": 130,
      "ChurnRate": 0.09180790960451977
    },
    {
      "ChargeGroup": "Low",
      "Total": 1397,
      "Churned": 349,
      "ChurnRate": 0.24982104509663564
    },
    {
      "ChargeGroup": "Medium",
      "Total": 1415,
      "Churned": 424,
      "ChurnRate": 0.29964664310954064
    },
    {
      "ChargeGroup": "High",
      "Total": 1404,
      "Churned": 505,
      "ChurnRate": 0.3596866096866097
    },
    {
      "ChargeGroup": "Very High",
      "Total": 1400,
      "Churned": 461,
      "ChurnRate": 0.3292857142857143
    }
  ],
  "feature_importance": [
    {
      "Feature": "TotalCharges",
      "Importance": 0.18235307999337164
    },
    {
      "Feature": "MonthlyCharges",
      "Importance": 0.1814793149326265
    },
    {
      "Feature": "tenure",
      "Importance": 0.15617543297220482
    },
    {
      "Feature": "Contract",
      "Importance": 0.08503992768356593
    },
    {
      "Feature": "PaymentMethod",
      "Importance": 0.04991864096279684
    },
    {
      "Feature": "OnlineSecurity",
      "Importance": 0.04685989706705329
    },
    {
      "Feature": "TechSupport",
      "Importance": 0.043447022955214167
    },
    {
      "Feature": "gender",
      "Importance": 0.028325751511845448
    },
    {
      "Feature": "OnlineBackup",
      "Importance": 0.02722044585106431
    },
    {
      "Feature": "InternetService",
      "Importance": 0.02616920038454096
    }
  ],
  "confusion_matrix": [
    [
      1384,
      165
    ],
    [
      289,
      272
    ]
  ],
  "model_metrics": {
    "accuracy": 0.7848341232227488,
    "precision_churn": 0.6224256292906178,
    "recall_churn": 0.48484848484848486,
    "f1_churn": 0.5450901803607214,
    "precision_retained": 0.8272564255827854,
    "recall_retained": 0.8934796642995481
  },
  "high_risk_profiles": [
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 79.9,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 69.1,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 94.0,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Female",
      "Contract": "Month-to-month",
      "MonthlyCharges": 85.8,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Female",
      "Contract": "Month-to-month",
      "MonthlyCharges": 79.55,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 93.55,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 35.55,
      "tenure": 1,
      "InternetService": "DSL",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 35.45,
      "tenure": 1,
      "InternetService": "DSL",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 79.6,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 1.0
    },
    {
      "gender": "Male",
      "Contract": "Month-to-month",
      "MonthlyCharges": 90.55,
      "tenure": 1,
      "InternetService": "Fiber optic",
      "Churn_Probability": 0.99
    }
  ]
};