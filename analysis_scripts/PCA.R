library(tidyverse)
library(psych)

inputPath <- file.path(
  "/Volumes",
  "NeuroPad",
  "projects",
  "2026-age-cognitive-reserve-working-memory"
)

# Load participant-level data
participants1 <- read.csv(
  file.path(
    inputPath,
    "demographic_data",
    "experiment1_participant_data.csv"
  )
)

participants2 <- read.csv(
  file.path(
    inputPath,
    "demographic_data",
    "experiment2_participant_data.csv"
  )
)

# Load trial-level experimental results
results1 <- read.csv(
  file.path(
    inputPath,
    "collated_data",
    "Experiment1_results.csv"
  )
)

results2 <- read.csv(
  file.path(
    inputPath,
    "collated_data",
    "Experiment2_results.csv"
  )
)


######## EXPERIMENT 1 ########

# Select participant-level variables for PCA
CR1_PCA <- participants1 %>%
  select(
    CRIq_education,
    CRIq_work,
    CRIq_leisure,
    NART_IQ
  )

# Run one-component PCA
pca_CR1_result <- principal(
  CR1_PCA,
  nfactors = 1,
  rotate = "none",
  scores = TRUE,
  missing = TRUE,
  impute = "median",
  cor = "cor",
  residuals = TRUE
)

# Print PCA results
print(pca_CR1_result)
print(pca_CR1_result$loadings)

# Add PCA scores to participant data
participants1$CR1_composite <- pca_CR1_result$scores[, 1]

# Reverse the component if all loadings are negative
if (all(as.numeric(pca_CR1_result$loadings[, 1]) < 0)) {
  participants1$CR1_composite <-
    -participants1$CR1_composite
}

# Check that participant IDs are unique
stopifnot(!anyDuplicated(participants1$participant_id))

# Summarise trial-level error by participant and load
results1_summary <- results1 %>%
  group_by(
    participant_id,
    load
  ) %>%
  summarise(
    mean_error = if_else(
      all(is.na(error)),
      NA_real_,
      mean(error, na.rm = TRUE)
    ),
    n_trials = sum(!is.na(error)),
    .groups = "drop"
  ) %>%
  mutate(
    load = as.factor(load)
  )

# Join participant variables and PCA score
df1_final <- results1_summary %>%
  left_join(
    participants1 %>%
      select(
        participant_id,
        age,
        age_group,
        gender,
        NART,
        NART_IQ,
        CRIq_education,
        CRIq_work,
        CRIq_leisure,
        CRIq,
        CR1_composite
      ),
    by = "participant_id"
  )

# Check for unmatched participant IDs
unmatched_exp1 <- df1_final %>%
  filter(is.na(age))

if (nrow(unmatched_exp1) > 0) {
  warning(
    nrow(unmatched_exp1),
    " Experiment 1 rows did not match the participant data."
  )
}
  # Save Experiment 1 analysis dataset
  write.csv(
    df1_final,
    file.path(
      inputPath,
      "collated_data",
      "data_exp1.csv"
    ),
    row.names = FALSE
  )
 
  
  ######## EXPERIMENT 2 ########
  
  # Select participant-level variables for PCA
  CR2_PCA <- participants2 %>%
    select(
      CRIq_education,
      CRIq_work,
      CRIq_leisure,
      NART_IQ
    )
  
  # Run one-component PCA
  pca_CR2_result <- principal(
    CR2_PCA,
    nfactors = 1,
    rotate = "none",
    scores = TRUE,
    missing = TRUE,
    impute = "median",
    cor = "cor",
    residuals = TRUE
  )
  
  # Print PCA results
  print(pca_CR2_result)
  print(pca_CR2_result$loadings)
  
  # Add PCA scores to participant data
  participants2$CR2_composite <- pca_CR2_result$scores[, 1]
  
  # Reverse the component if all loadings are negative
  if (all(as.numeric(pca_CR2_result$loadings[, 1]) < 0)) {
    participants2$CR2_composite <-
      -participants2$CR2_composite
  }
  
  # Check that participant IDs are unique
  stopifnot(!anyDuplicated(participants2$participant_id))
  
  # Summarise trial-level error by participant, condition, and load
  results2_summary <- results2 %>%
    group_by(
      participant_id,
      manipulation,
      load
    ) %>%
    summarise(
      mean_error = if_else(
        all(is.na(error)),
        NA_real_,
        mean(error, na.rm = TRUE)
      ),
      n_trials = sum(!is.na(error)),
      .groups = "drop"
    ) %>%
    mutate(
      condition = as.factor(manipulation),
      load = as.factor(load)
    )
  
  # Join participant variables and PCA score
  df2_final <- results2_summary %>%
    left_join(
      participants2 %>%
        select(
          participant_id,
          age,
          age_group,
          gender,
          NART,
          NART_IQ,
          CRIq_education,
          CRIq_work,
          CRIq_leisure,
          CRIq,
          CR2_composite
        ),
      by = "participant_id"
    )
  
  # Check for unmatched participant IDs
  unmatched_exp2 <- df2_final %>%
    filter(is.na(age))
  
  if (nrow(unmatched_exp2) > 0) {
    warning(
      nrow(unmatched_exp2),
      " Experiment 2 rows did not match the participant data."
    )
  }
  
  # Save Experiment 2 analysis dataset
  write.csv(
    df2_final,
    file.path(
      inputPath,
      "collated_data",
      "data_exp2.csv"
    ),
    row.names = FALSE
  )
  
  