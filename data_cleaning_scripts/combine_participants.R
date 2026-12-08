
# CREATE EXPERIMENT 1 AND EXPERIMENT 2 RESULTS FILES


library(tidyverse)
library(data.table)
library(readxl)
library(stringr)


# PATHS


inputPath <- file.path(
  "/Volumes",
  "NeuroPAD",
  "projects",
  "2026-age-cognitive-reserve-working-memory"
)

demographic_directory <- file.path(
  inputPath,
  "demographic_data"
)

block_order_directory <- file.path(
  inputPath,
  "Block_order"
)

output_directory <- file.path(
  inputPath,
  "collated_data"
)

dir.create(
  output_directory,
  recursive = TRUE,
  showWarnings = FALSE
)


# HELPER FUNCTION: CREATE MEAN AND MEDIAN GROUPS


create_reserve_groups <- function(df) {
  
  grouping_variables <- c(
    "NART_IQ",
    "CRIq",
    "CRIq_education",
    "CRIq_work",
    "CRIq_leisure"
  )
  
  missing_variables <- setdiff(
    grouping_variables,
    names(df)
  )
  
  if (length(missing_variables) > 0) {
    stop(
      "The participant file is missing these variables: ",
      paste(missing_variables, collapse = ", ")
    )
  }
  
  for (variable in grouping_variables) {
    
    values <- df[[variable]]
    
    variable_mean <- mean(
      values,
      na.rm = TRUE
    )
    
    variable_median <- median(
      values,
      na.rm = TRUE
    )
    
    df[[paste0(variable, "_mean_group")]] <- case_when(
      is.na(values) ~ NA_character_,
      values > variable_mean ~ "high",
      TRUE ~ "low"
    )
    
    df[[paste0(variable, "_median_group")]] <- case_when(
      is.na(values) ~ NA_character_,
      values > variable_median ~ "high",
      TRUE ~ "low"
    )
  }
  
  df
}


# HELPER FUNCTION: CHECK JOIN KEYS


check_unique_keys <- function(
    data,
    keys,
    data_name
) {
  
  duplicate_keys <- data %>%
    count(
      across(all_of(keys)),
      name = "number_of_rows"
    ) %>%
    filter(number_of_rows > 1)
  
  if (nrow(duplicate_keys) > 0) {
    stop(
      data_name,
      " contains duplicate join keys. ",
      "This would duplicate rows during the join."
    )
  }
}


# HELPER FUNCTION: CHECK UNMATCHED BLOCK ORDER


check_missing_block_order <- function(
    data,
    order_variable,
    experiment_name
) {
  
  missing_order <- data %>%
    filter(is.na(.data[[order_variable]])) %>%
    distinct(
      participant_id,
      load_id
    )
  
  if (nrow(missing_order) > 0) {
    
    warning(
      experiment_name,
      ": block-order information was not found for ",
      nrow(missing_order),
      " participant/load_id combinations."
    )
    
    print(missing_order)
  }
}


# HELPER FUNCTION: CHECK UNMATCHED PARTICIPANT DATA


check_missing_participant_data <- function(
    results_data,
    participant_data,
    experiment_name
) {
  
  missing_participants <- setdiff(
    unique(results_data$participant_id),
    unique(participant_data$participant_id)
  )
  
  if (length(missing_participants) > 0) {
    warning(
      experiment_name,
      ": participant data were not found for: ",
      paste(missing_participants, collapse = ", ")
    )
  }
}


# EXPERIMENT 1


experiment1_results_directory <- file.path(
  inputPath,
  "output",
  "experiment_1"
)

experiment1_participant_file <- file.path(
  demographic_directory,
  "experiment1_participant_data.csv"
)

experiment1_block_order_file <- file.path(
  block_order_directory,
  "experiment1_blockorder.xlsx"
)


# CHECK EXPERIMENT 1 PATHS


if (!dir.exists(experiment1_results_directory)) {
  stop(
    "Experiment 1 results directory does not exist: ",
    experiment1_results_directory
  )
}

if (!file.exists(experiment1_participant_file)) {
  stop(
    "Experiment 1 participant file does not exist: ",
    experiment1_participant_file
  )
}

if (!file.exists(experiment1_block_order_file)) {
  stop(
    "Experiment 1 block-order file does not exist: ",
    experiment1_block_order_file
  )
}


# READ EXPERIMENT 1 PARTICIPANT DATA


experiment1_participant_data <- fread(
  experiment1_participant_file,
  data.table = FALSE
) %>%
  mutate(
    participant_id = str_trim(
      as.character(participant_id)
    )
  )

check_unique_keys(
  data = experiment1_participant_data,
  keys = "participant_id",
  data_name = "Experiment 1 participant data"
)


# READ EXPERIMENT 1 BLOCK ORDER


experiment1_block_order <- read_excel(
  experiment1_block_order_file,
  sheet = "Sheet2"
) %>%
  transmute(
    participant_id = str_trim(
      as.character(participant_id)
    ),
    load_id = str_trim(
      as.character(load_id)
    ),
    order = as.integer(order)
  )

check_unique_keys(
  data = experiment1_block_order,
  keys = c(
    "participant_id",
    "load_id"
  ),
  data_name = "Experiment 1 block-order data"
)


# FIND EXPERIMENT 1 BLOCK FILES

experiment1_files <- list.files(
  path = experiment1_results_directory,
  pattern = "_load[2-6]_[12]\\.csv$",
  full.names = TRUE,
  ignore.case = TRUE
)

if (length(experiment1_files) == 0) {
  stop(
    "No Experiment 1 files matched ",
    "*_load2_1.csv through *_load6_2.csv"
  )
}


# READ EXPERIMENT 1 BLOCK FILES


experiment1_results_list <- lapply(
  experiment1_files,
  function(file) {
    
    file_name <- basename(file)
    
    filename_parts <- str_match(
      file_name,
      "^(.+)_load([2-6])_([12])\\.csv$"
    )
    
    if (any(is.na(filename_parts))) {
      stop(
        "Could not parse Experiment 1 filename: ",
        file_name
      )
    }
    
    participant_id_from_file <- str_trim(
      filename_parts[1, 2]
    )
    
    load_from_file <- as.integer(
      filename_parts[1, 3]
    )
    
    block_from_file <- as.integer(
      filename_parts[1, 4]
    )
    
    load_id_from_file <- paste0(
      load_from_file,
      "_",
      block_from_file
    )
    
    df <- fread(
      file,
      data.table = FALSE
    )
    
    required_columns <- c(
      "count_1",
      "count_2",
      "missed",
      "wrong_clicked",
      "correct",
      "percentage"
    )
    
    missing_columns <- setdiff(
      required_columns,
      names(df)
    )
    
    if (length(missing_columns) > 0) {
      stop(
        file_name,
        " is missing these variables: ",
        paste(missing_columns, collapse = ", ")
      )
    }
    
    df %>%
      select(
        all_of(required_columns)
      ) %>%
      mutate(
        participant_id = participant_id_from_file,
        load = load_from_file,
        load_id = load_id_from_file,
        trial_order = row_number(),
        error = load_from_file - correct
      ) %>%
      select(
        participant_id,
        load,
        load_id,
        trial_order,
        count_1,
        count_2,
        missed,
        wrong_clicked,
        correct,
        error,
        percentage
      )
  }
)

experiment1_results <- bind_rows(
  experiment1_results_list
)


# ADD EXPERIMENT 1 BLOCK ORDER


experiment1_results <- experiment1_results %>%
  left_join(
    experiment1_block_order,
    by = c(
      "participant_id",
      "load_id"
    )
  )

check_missing_block_order(
  data = experiment1_results,
  order_variable = "order",
  experiment_name = "Experiment 1"
)


# ADD EXPERIMENT 1 PARTICIPANT DATA


check_missing_participant_data(
  results_data = experiment1_results,
  participant_data = experiment1_participant_data,
  experiment_name = "Experiment 1"
)

experiment1_results <- experiment1_results %>%
  left_join(
    experiment1_participant_data,
    by = "participant_id"
  ) %>%
  create_reserve_groups() %>%
  arrange(
    participant_id,
    load,
    load_id,
    trial_order
  )


# REORDER EXPERIMENT 1 COLUMNS


experiment1_results <- experiment1_results %>%
  select(
    participant_id,
    load,
    load_id,
    order,
    trial_order,
    count_1,
    count_2,
    missed,
    wrong_clicked,
    correct,
    error,
    percentage,
    age,
    age_group,
    gender,
    NART,
    NART_IQ,
    CRIq,
    CRIq_education,
    CRIq_work,
    CRIq_leisure,
    NART_IQ_mean_group,
    CRIq_mean_group,
    CRIq_education_mean_group,
    CRIq_work_mean_group,
    CRIq_leisure_mean_group,
    NART_IQ_median_group,
    CRIq_median_group,
    CRIq_education_median_group,
    CRIq_work_median_group,
    CRIq_leisure_median_group
  )


# SAVE EXPERIMENT 1 RESULTS


write_csv(
  experiment1_results,
  file.path(
    output_directory,
    "Experiment1_results.csv"
  ),
  na = ""
)


# EXPERIMENT 2


experiment2_results_directory <- file.path(
  inputPath,
  "output",
  "experiment_2"
)

experiment2_participant_file <- file.path(
  demographic_directory,
  "experiment2_participant_data.csv"
)

experiment2_block_order_file <- file.path(
  block_order_directory,
  "experiment2_blockorder.xlsx"
)


# CHECK EXPERIMENT 2 PATHS


if (!dir.exists(experiment2_results_directory)) {
  stop(
    "Experiment 2 results directory does not exist: ",
    experiment2_results_directory
  )
}

if (!file.exists(experiment2_participant_file)) {
  stop(
    "Experiment 2 participant file does not exist: ",
    experiment2_participant_file
  )
}

if (!file.exists(experiment2_block_order_file)) {
  stop(
    "Experiment 2 block-order file does not exist: ",
    experiment2_block_order_file
  )
}


# READ EXPERIMENT 2 PARTICIPANT DATA


experiment2_participant_data <- fread(
  experiment2_participant_file,
  data.table = FALSE
) %>%
  mutate(
    participant_id = str_trim(
      as.character(participant_id)
    )
  )

check_unique_keys(
  data = experiment2_participant_data,
  keys = "participant_id",
  data_name = "Experiment 2 participant data"
)


# READ EXPERIMENT 2 BLOCK ORDER


# Sheet1 has one row per participant and load_id.
# The spreadsheet's "order" column corresponds to the
# required output variable named "block_order".

experiment2_block_order <- read_excel(
  experiment2_block_order_file,
  sheet = "Sheet1"
) %>%
  transmute(
    participant_id = str_trim(
      as.character(participant_id)
    ),
    load_id = str_trim(
      as.character(load_id)
    ),
    block_order = as.integer(order)
  )

check_unique_keys(
  data = experiment2_block_order,
  keys = c(
    "participant_id",
    "load_id"
  ),
  data_name = "Experiment 2 block-order data"
)


# FIND EXPERIMENT 2 BLOCK FILES


experiment2_files <- list.files(
  path = experiment2_results_directory,
  pattern = "_load[2-4]_[1-4]\\.csv$",
  full.names = TRUE,
  ignore.case = TRUE
)

if (length(experiment2_files) == 0) {
  stop(
    "No Experiment 2 files matched ",
    "*_load2_1.csv through *_load4_4.csv"
  )
}


# READ EXPERIMENT 2 BLOCK FILES


experiment2_results_list <- lapply(
  experiment2_files,
  function(file) {
    
    file_name <- basename(file)
    
    filename_parts <- str_match(
      file_name,
      "^(.+)_load([2-4])_([1-4])\\.csv$"
    )
    
    if (any(is.na(filename_parts))) {
      stop(
        "Could not parse Experiment 2 filename: ",
        file_name
      )
    }
    
    participant_id_from_file <- str_trim(
      filename_parts[1, 2]
    )
    
    load_from_file <- as.integer(
      filename_parts[1, 3]
    )
    
    block_from_file <- as.integer(
      filename_parts[1, 4]
    )
    
    load_id_from_file <- paste0(
      load_from_file,
      "_",
      block_from_file
    )
    
    manipulation_from_file <- case_when(
      block_from_file %in% c(1L, 2L) ~ "maintenance",
      block_from_file %in% c(3L, 4L) ~ "manipulation",
      TRUE ~ NA_character_
    )
    
    df <- fread(
      file,
      data.table = FALSE
    )
    
    required_columns <- c(
      "count_1",
      "count_2",
      "missed",
      "wrong_clicked",
      "correct",
      "percentage"
    )
    
    missing_columns <- setdiff(
      required_columns,
      names(df)
    )
    
    if (length(missing_columns) > 0) {
      stop(
        file_name,
        " is missing these variables: ",
        paste(missing_columns, collapse = ", ")
      )
    }
    
    df %>%
      select(
        all_of(required_columns)
      ) %>%
      mutate(
        participant_id = participant_id_from_file,
        load = load_from_file,
        load_id = load_id_from_file,
        trial_order = row_number(),
        manipulation = manipulation_from_file,
        error = load_from_file - correct
      ) %>%
      select(
        participant_id,
        load,
        load_id,
        trial_order,
        manipulation,
        count_1,
        count_2,
        missed,
        wrong_clicked,
        correct,
        error,
        percentage
      )
  }
)

experiment2_results <- bind_rows(
  experiment2_results_list
)


# ADD EXPERIMENT 2 BLOCK ORDER


experiment2_results <- experiment2_results %>%
  left_join(
    experiment2_block_order,
    by = c(
      "participant_id",
      "load_id"
    )
  )

check_missing_block_order(
  data = experiment2_results,
  order_variable = "block_order",
  experiment_name = "Experiment 2"
)


# ADD EXPERIMENT 2 PARTICIPANT DATA


check_missing_participant_data(
  results_data = experiment2_results,
  participant_data = experiment2_participant_data,
  experiment_name = "Experiment 2"
)

experiment2_results <- experiment2_results %>%
  left_join(
    experiment2_participant_data,
    by = "participant_id"
  ) %>%
  create_reserve_groups() %>%
  arrange(
    participant_id,
    load,
    load_id,
    trial_order
  )


# REORDER EXPERIMENT 2 COLUMNS


experiment2_results <- experiment2_results %>%
  select(
    participant_id,
    load,
    load_id,
    block_order,
    trial_order,
    manipulation,
    count_1,
    count_2,
    missed,
    wrong_clicked,
    correct,
    error,
    percentage,
    age,
    age_group,
    gender,
    NART,
    NART_IQ,
    CRIq,
    CRIq_education,
    CRIq_work,
    CRIq_leisure,
    NART_IQ_mean_group,
    CRIq_mean_group,
    CRIq_education_mean_group,
    CRIq_work_mean_group,
    CRIq_leisure_mean_group,
    NART_IQ_median_group,
    CRIq_median_group,
    CRIq_education_median_group,
    CRIq_work_median_group,
    CRIq_leisure_median_group
  )


# SAVE EXPERIMENT 2 RESULTS


write_csv(
  experiment2_results,
  file.path(
    output_directory,
    "Experiment2_results.csv"
  ),
  na = ""
)


# FINAL VALIDATION


message(
  "Experiment 1 saved with ",
  nrow(experiment1_results),
  " rows and ",
  ncol(experiment1_results),
  " columns."
)

message(
  "Experiment 2 saved with ",
  nrow(experiment2_results),
  " rows and ",
  ncol(experiment2_results),
  " columns."
)

message(
  "Output directory: ",
  output_directory
)