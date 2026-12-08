library(openxlsx)
library("tidyverse")
library(readr)
library(dplyr)
library(tidyr)
library(data.table)
library(stringr)
load_number<-c(2,3,4,5,6)
inputPath <- file.path ("/Volumes","NeuroPad", "projects", "2026-age-cognitive-reserve-working-memory")
participant_file <-file.path(inputPath, "demographic_data", "experiment1_participant_data.csv")
participants <- read.csv(participant_file)


results_list<-list()
for (p in participants$participant_id){
  for (i in load_number) {
    
    file_path1 <- file.path(
      inputPath,"raw_data","experiment_1", 
      paste0("Experiment1_load",i, "_2"),
      "data", 
      paste0(p, ".csv")
    )
    # Read in CSV files
    df <- fread(file_path1)
    df <- df[-1]
    
    
    
    # Remove extraneous columns
    df <- df %>%
      select(
        contains("clicked_square_names") | (starts_with("S") & (ends_with('x') | ends_with('y')))
      )
    
    # Count number of columns in df
    count_cols <- ncol(df)
    
    # Create vector containing 2:count_cols, by 2s
    S_cols <- seq(2, count_cols, 2)
    
    # Replace values in columns containing "_x"
    x_columns <- colnames(df)[grepl("_x", colnames(df))]
    if (length(x_columns) > 0) {
      for (col_name in x_columns) {
        df[, (col_name) := ifelse(get(col_name) == "-0.1875", "A",
                                  ifelse(get(col_name) == "-0.1125", "B",
                                         ifelse(get(col_name) == "-0.0375", "C",
                                                ifelse(get(col_name) == "0.0375", "D",
                                                       ifelse(get(col_name) == "0.1125", "E",
                                                              ifelse(get(col_name) == "0.1875", "F", get(col_name)))))))]
      }
    }
    
    # Replace values in columns containing "_y"
    y_columns <- colnames(df)[grepl("_y", colnames(df))]
    if (length(y_columns) > 0) {
      for (col_name in y_columns) {
        df[, (col_name) := ifelse(get(col_name) == "0.2625", "1",
                                  ifelse(get(col_name) == "0.1875", "2",
                                         ifelse(get(col_name) == "0.1125", "3",
                                                ifelse(get(col_name) == "0.0375", "4",
                                                       ifelse(get(col_name) == "-0.0375", "5",
                                                              ifelse(get(col_name) == "-0.1125", "6",
                                                                     ifelse(get(col_name) == "-0.1875", "7",
                                                                            ifelse(get(col_name) == "-0.2625", "8", get(col_name)))))))))]
      }
      # Merge columns as specified
      merged_cols <- character(0)
      for (j in 1:i) {
        x_col <- paste0("S", j, "_x")
        y_col <- paste0("S", j, "_y")
        merged_col <- paste(df[[x_col]], df[[y_col]], sep = "")
        df[, (paste0("S", j))] <- merged_col
        merged_cols <- c(merged_cols, paste0("S", j))
      }
      
      # Remove the original 'S' columns
      
      df<-df%>%select(-(contains("_x")))
      df<-df%>%select(-(contains("_y")))
      
      #remove extra characters from clicked_square_names
      df$clicked_square_names<-gsub(',','',df$clicked_square_names,fixed=T)
      df$clicked_square_names<-gsub('[','',df$clicked_square_names,fixed = T)
      df$clicked_square_names<-gsub(']','',df$clicked_square_names,fixed = T)
      df$clicked_square_names<-gsub("'","",df$clicked_square_names,fixed = T)
      
      #list
      df$clicked_square_names<-lapply(df$clicked_square_names,function(x) {
        if (is.character(x)){
          unlist(strsplit(x, split = " "))
        } else {
          NA
        }
      })
      
      #df<-df%>% unite(squares_on_screen, contains("S1"|"S2"|"S3"|"S4"|"S5"|"S6"),sep = ", ")
      
      library(stringr)
      
      # List of patterns to match in column names
      patterns_to_match <- c("S1", "S2", "S3", "S4","S5","S6")
      
      # Filter columns that match any of the patterns
      matching_columns <- df %>%
        select(matches(paste(patterns_to_match, collapse = "|")))
      
      # Check if there are matching columns before uniting
      if (ncol(matching_columns) > 0) {
        df <- df %>%
          unite(squares_on_screen, all_of(colnames(matching_columns)), sep = " ")
      }
      df$squares_on_screen<-lapply(df$squares_on_screen,function(x){
        if(is.character(x)){
          unlist(strsplit(x, split = " "))
        } else{
          NA
        }
      }) 
      df$count_1<-lengths(df$clicked_square_names)
      df$count_2<-lengths(df$squares_on_screen)
      df<-df%>%
        rowwise()%>%
        mutate(
          correct = sum(clicked_square_names %in% squares_on_screen),
          wrong_clicked = sum(!clicked_square_names %in% squares_on_screen),
          missed = sum(!squares_on_screen %in% clicked_square_names)
        )
      
      results_list[[as.character(i)]] <- df
    }
    
  }
  
  load2<-results_list$'2'
  load3<-results_list$'3'
  load4<-results_list$'4'
  load5<-results_list$'5'
  load6<-results_list$'6'
  
  load2<-as.data.frame(load2)
  load3<-as.data.frame(load3)
  load4<-as.data.frame(load4)
  load5<-as.data.frame(load5)
  load6<-as.data.frame(load6)
  
  load2$percentage<-(load2$correct/load2$count_2)*100
  load3$percentage<-(load3$correct/load3$count_2)*100
  load4$percentage<-(load4$correct/load4$count_2)*100
  load5$percentage<-(load5$correct/load5$count_2)*100
  load6$percentage<-(load6$correct/load6$count_2)*100
  
  load2$clicked_square_names<-NULL
  load2$squares_on_screen<-NULL
  load3$clicked_square_names<-NULL
  load3$squares_on_screen<-NULL
  load4$clicked_square_names<-NULL
  load4$squares_on_screen<-NULL
  load5$clicked_square_names<-NULL
  load5$squares_on_screen<-NULL
  load6$clicked_square_names<-NULL
  load6$squares_on_screen<-NULL
  
  write.csv(load2, file.path(inputPath,"output", "merged_results","experiment_1", "trial_by_trial_analysis", paste0(p, "_load2_2.csv")))
  write.csv(load3, file.path(inputPath,"output", "merged_results","experiment_1", "trial_by_trial_analysis", paste0(p, "_load3_2.csv")))
  write.csv(load4, file.path(inputPath,"output", "merged_results","experiment_1", "trial_by_trial_analysis", paste0(p, "_load4_2.csv")))
  write.csv(load5, file.path(inputPath,"output", "merged_results","experiment_1", "trial_by_trial_analysis", paste0(p, "_load5_2.csv")))
  write.csv(load6, file.path(inputPath,"output", "merged_results","experiment_1", "trial_by_trial_analysis", paste0(p, "_load6_2.csv")))
  
  out_dir <- file.path(inputPath, "output", "experiment_1")
  
  # Create the directory path if it doesn't already exist
  if (!dir.exists(out_dir)) {
    dir.create(out_dir, recursive = TRUE)
  }
  
  for (i in 2:6) {
    obj_name <- paste0("load", i)
    write.csv(get(obj_name), file.path(out_dir, paste0(p, "_", obj_name, "_2.csv")), row.names = FALSE)
  }
}
