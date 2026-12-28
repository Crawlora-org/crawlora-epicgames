use crawlora_epicgames::{Client, EpicgamesSearchParams, ModelEpicgamesSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .epicgames
        .search(EpicgamesSearchParams {
            keywords: Some("Hades".to_owned()),
            count: Some(5),
            ..Default::default()
        })
        .await?;
    let data: ModelEpicgamesSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
