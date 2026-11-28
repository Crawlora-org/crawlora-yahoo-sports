use crawlora_yahoo_sports::{
    Client, ModelYahoosportsDropdownCatalogResponseDoc, YahooSportsDropdownCatalogParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .yahoo_sports
        .dropdown_catalog(Default::default())
        .await?;
    let data: ModelYahoosportsDropdownCatalogResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
